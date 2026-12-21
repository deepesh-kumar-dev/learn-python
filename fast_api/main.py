from fastapi import FastAPI, Request
from pydantic import BaseModel


class ProductBlueprint(BaseModel):
    id: int = 0
    name: str
    price: int = 0
    description: str = ""


products = []


def create_product(product: ProductBlueprint):
    product.id = len(products) + 1
    products.append(product)
    return product


def read_product(product_id: int):
    for product in products:
        if product.id == product_id:
            return product
    return None


def update_product(updated_product: ProductBlueprint):
    for index, product in enumerate(products):
        if product.id == updated_product.id:
            products[index] = updated_product
            return updated_product
    return None


def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product.id == product_id:
            products.pop(index)
            return f"Product with id: {product_id} deleted successfully"
    return "Product not found to delete."


def get_products():
    return products


def get_product(product_id: int):
    return products[product_id] if len(products) > product_id else None


app = FastAPI()


@app.get("/")
def home():
    return "Welcome to home route"


@app.get("/product/{product_id}")
def product_by_path(product_id: int):
    found_product = get_product(product_id)
    return found_product if found_product else "Requested product not found."


@app.get("/product")
def product_by_query(request: Request):
    query_params = dict(request.query_params)
    try:
        found_product = get_product(int(query_params["id"]))
        return found_product if found_product else "Requested product not found."
    except (KeyError, ValueError):
        return "Please provide query param 'id' with integer value in the request."


@app.post("/create-product")
def create_product_route(product_data: ProductBlueprint):
    created_product = create_product(product_data)
    if created_product.id:
        return "Product created successfully."
    return "Something went wrong while creating the product."


@app.get("/get-product/{product_id}")
def get_product_route(product_id: int):
    product = read_product(product_id)
    if product is None:
        return "Requested product not found."
    return product


@app.patch("/update-product")
def update_product_route(updated_product_data: ProductBlueprint):
    updated_product = update_product(updated_product_data)
    if updated_product is not None:
        return updated_product
    return f"No product found with id: {updated_product_data}"


@app.delete("/delete-product/{product_id}")
def delete_product_route(product_id: int):
    return delete_product(product_id)


@app.get("/list-products")
def list_products_route():
    return get_products()
