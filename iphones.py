from fastapi import APIRouter, Request, HTTPException # Thêm HTTPException ở đây

router = APIRouter(prefix="/iphones", tags=["Iphones"])

iphones = [
    {"id": 1, "name": "iPhone 14 128GB", "price": 13890000, "image": "iPhone14_128GB.png", "isHot": False},
    {"id": 2, "name": "iPhone 16e 128GB", "price": 12490000, "image": "iPhone16e_128GB.png","isHot": True},
    {"id": 3, "name": "OPPO A3 8GB 128GB", "price": 4290000, "image": "OPPOA3_8GB128GB.png"},
    {"id": 4, "name": "OPPO A3x 6GB 128GB", "price": 3690000, "image": "OPPOA3x_6GB128GB.png"},
    {"id": 5, "name": "OPPO Reno13 5G 12GB 256GB", "price": 7390000, "image": "OPPOReno13_5G12GB256GB.png"},
    {"id": 6, "name": "Samsung Galaxy S24FE 5G 8GB 256GB", "price": 13890000, "image": "SamsungGalaxyS24_FE_5G8GB256GB.png", "isHot": True},
    {"id": 7, "name": "Vivo Y03 4GB 128GB(2)", "price": 2490000, "image": "Vivo_2.png"},
    {"id": 8, "name": "Vivo Y03 4GB 128GB", "price": 2490000, "image": "VivoY03_4GB128GB.png", "isHot": True},
    {"id": 9, "name": "Vivo Y04 4GB 64GB", "price": 2490000, "image": "VivoY04_4GB64GB.png", "isHot": False},
    {"id": 10,"name": "Xiaomi Redmi 13x 8GB 128GB", "price": 3290000, "image": "XiaomiRedmi13x_8GB128GB.png"},
]

# Endpoint lấy danh sách
@router.get("")
def get_iphones(request: Request):
    base_url = str(request.base_url)
    return [
        {
            **p,
            "image": f"{base_url}assets/{p['image']}"
        }
        for p in iphones
    ]

# Endpoint lấy chi tiết theo ID
@router.get("/{iphone_id}")
def get_iphone_detail(iphone_id: int, request: Request):
    base_url = str(request.base_url)
    # Tìm sản phẩm theo id
    for p in iphones:
        if p["id"] == iphone_id:
            return {
                **p,
                "image": f"{base_url}assets/{p['image']}"
            }
    # Nếu không tìm thấy, trả về lỗi 404
    raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")