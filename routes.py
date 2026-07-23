from fastapi import APIRouter

router = APIRouter()

@router.get("/users")
def get_data():
    return {"message": "Get Data"}

@router.post("/users/post")
def post_data():
    return {"message": "Post Data"}

@router.put("/users/put")
def put_data():
    return {"message": "Put Data"}

@router.patch("/users/patch")
def patch_data():
    return {"message": "Patch Data"}

@router.delete("/users/delete")
def delete_data():
    return {"message": "Delete Data"}