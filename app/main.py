from fastapi import FastAPI
from faststream.rabbit.fastapi import RabbitRouter
import uvicorn

app = FastAPI()
router = RabbitRouter()

@router.post("/order")
async def make_order(name:str):
    await router.broker.publish(
        f'New order: {name}',
        queue="orders"
    )
    return {"data": "OK"}

app.include_router(router)

if __name__ == "__main__":
        uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )