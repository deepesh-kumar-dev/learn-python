from fastapi import FastAPI

def GetProducts():
    products = []
    for i in range(10):
        products.append(
            {
                "id": i,
                "name": f"Product {i + 1}",
                "price": "$50",
                "description": f"This is product {i + 1}"
            }
        )
    return products

def GetProduct(product_id):
    products = GetProducts()
    return products[product_id] if len(products) > product_id else None

app = FastAPI()

@app.get("/")
def home():
    return "Welcome to home route"

@app.get("/products")
def products():
    return GetProducts()

@app.get("/product/{product_id}")
def product(product_id:int):
    product = GetProduct(product_id)
    return product if product else "Requested product not found."