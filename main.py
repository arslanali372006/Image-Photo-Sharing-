import uvicorn 

if __name__ == "__main__":
    uvicorn.run("photo_video_sharing_app_fastapi.app:app", host="0.0.0.0", port=8000, reload=True)