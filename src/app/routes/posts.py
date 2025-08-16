from fastapi import APIRouter, Depends, HTTPException
from app.database import db
from app.routes.users import get_current_user
from datetime import datetime
from bson import ObjectId

router = APIRouter(prefix="/api/posts", tags=["Posts"])

# ---- Helpers ----
def serialize_doc(doc):
    if not doc:
        return None
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

# ---- Routes ----

@router.post("/")
async def create_post(post: dict, user=Depends(get_current_user)):
    post.update({
        "author": user["email"],
        "created_at": datetime.utcnow(),
        "likes": [],
        "comments": []
    })
    res = await db.posts.insert_one(post)
    new_post = await db.posts.find_one({"_id": res.inserted_id})
    return serialize_doc(new_post)


@router.get("/")
async def get_posts():
    posts = []
    async for p in db.posts.find():
        posts.append(serialize_doc(p))
    return posts


@router.get("/{id}")
async def get_post(id: str):
    post = await db.posts.find_one({"_id": ObjectId(id)})
    if not post:
        raise HTTPException(404, "Post not found")
    return serialize_doc(post)


@router.put("/{id}")
async def update_post(id: str, data: dict, user=Depends(get_current_user)):
    post = await db.posts.find_one({"_id": ObjectId(id)})
    if not post:
        raise HTTPException(404, "Not found")
    if post["author"] != user["email"]:
        raise HTTPException(403, "Not your post")

    await db.posts.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"content": data["content"], "updated_at": datetime.utcnow()}}
    )
    updated = await db.posts.find_one({"_id": ObjectId(id)})
    return serialize_doc(updated)


@router.delete("/{id}")
async def delete_post(id: str, user=Depends(get_current_user)):
    post = await db.posts.find_one({"_id": ObjectId(id)})
    if not post:
        raise HTTPException(404, "Not found")
    if post["author"] != user["email"]:
        raise HTTPException(403, "Not your post")

    await db.posts.delete_one({"_id": ObjectId(id)})
    return {"message": "Deleted"}


@router.post("/{id}/like")
async def like_post(id: str, user=Depends(get_current_user)):
    post = await db.posts.find_one({"_id": ObjectId(id)})
    if not post:
        raise HTTPException(404, "Not found")
    if user["email"] in post["likes"]:
        raise HTTPException(400, "Already liked")

    await db.posts.update_one(
        {"_id": ObjectId(id)},
        {"$push": {"likes": user["email"]}}
    )
    updated = await db.posts.find_one({"_id": ObjectId(id)})
    return serialize_doc(updated)


@router.post("/{id}/comment")
async def add_comment(id: str, body: dict, user=Depends(get_current_user)):
    comment = {
        "user": user["email"],
        "text": body["text"],
        "created_at": datetime.utcnow()
    }
    await db.posts.update_one(
        {"_id": ObjectId(id)},
        {"$push": {"comments": comment}}
    )
    updated = await db.posts.find_one({"_id": ObjectId(id)})
    return serialize_doc(updated)


@router.get("/{id}/comments")
async def get_comments(id: str):
    post = await db.posts.find_one({"_id": ObjectId(id)})
    if not post:
        raise HTTPException(404, "Not found")
    return post.get("comments", [])
