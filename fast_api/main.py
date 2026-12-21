from fastapi import FastAPI, Request
from pydantic import BaseModel

class productBluprint(BaseModel):
    id: int = 0
    name: str
    price: int = 0
    description: str = ""

products = []

def CreateProduct(product: productBluprint):
    product.id = len(products) + 1
    products.append(product)
    return product

def ReadProduct(id: int):
    for product in products:
        if product.id == id:
            return product
    return None

def UpdateProduct(updated_product: productBluprint):
    for index, product in enumerate(products):
        if product.id == updated_product.id:
            products[index] = updated_product
            return updated_product
    return None

def DeleteProduct(id: int):
    for index, product in enumerate(products):
        if product.id == id:
            products.pop(index)
            return f"Product with id: {id} deleted successfully"
    return f"Product not found to delete."

def GetProducts():
    return products

def GetProduct(product_id: int):
    return products[product_id] if len(products) > product_id else None

app = FastAPI()

@app.get("/")
def home():
    return "Welcome to home route"

@app.get("/product/{product_id}")
def product(product_id:int):
    product = GetProduct(product_id)
    return product if product else "Requested product not found."

@app.get("/product")
def product(request: Request):
    query_params = dict(request.query_params)
    try:
        product = GetProduct(int(query_params["id"]))
        return product if product else "Requested product not found."
    except:
        return "Prease provide query param 'id' with integer value in the request."

@app.post("/create-product")
def createProduct(product_data: productBluprint):
    created_product = CreateProduct(product_data)
    try:
        if created_product.id:
            return "Product created successfully."
    except:
        return "Something went wrong while creating the product."

@app.get("/get-product/{id}")
def getProduct(id: int):
    product = ReadProduct(id)
    if product == None:
        return "Requested product not found."
    return product

@app.patch("/update-product")
def updateProduct(updated_product_data: productBluprint):
    updated_product = UpdateProduct(updated_product_data)
    if updated_product != None:
        return updated_product
    return f"No product found with id: {updated_product_data}"

@app.delete("/delete-product/{id}")
def deleteProduct(id: int):
    return DeleteProduct(id)

@app.get("/list-products")
def listProducts():
    return GetProducts()
