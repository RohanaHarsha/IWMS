from fastapi import FastAPI

app = FastAPI(
    title = "Auth",
    description = "Handle Auth...",
    version = "1.0.0"
)

# In your auth service main.py

@app.get("/")
def root():
    return {
        "message": "Hello From Auth - Root"
    }

@app.get("/auth")  # Add this
def auth():
    return {
        "message": "Hello From Auth - /auth endpoint"
    }

if __name__ == "__main__" :
    import uvicorn

    print("Auth is on...")    
    
    uvicorn.run(
     
        "main:app",
        host="127.0.0.1",
        port=8001,
        reload=True
        
    )