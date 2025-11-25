CUSTOMERS = {
    "cust1": {
        "name": "Shalvin P Shaji",
        "email": "hello.shal@gmail.com",
        "mobile": "9797979797",
    },
    "cust2": {
        "name": "Tijo Joseph",
        "email": "hi.tijo@gmail.com",
        "mobile": "9292929292",
    },
}

ITEMS = {
    "item1": {"name": "monitor", "price": 110, "stock": 12},
    "item2": {"name": "cpu", "price": 109, "stock": 9},
    "item3": {"name": "mouse", "price": 42, "stock": 40},
    "item4": {"name": "USB", "price": 9, "stock": 200},
}

ORDERS = {
    "ord1": {
        "customer_id": "cust1",
        "date": "22-11-2025",
        "status": "Dispatched",
        "total": 219,
        "items": ["item1", "item2"],
    },
    "ord2": {
        "customer_id": "cust2",
        "date": "22-03-2025",
        "status": "Deliverd",
        "total": 151,
        "items": ["item2", "item3"],
    },
    "ord3": {
        "customer_id": "cust1",
        "date": "19-11-2025",
        "status": "Shipped",
        "total": 60,
        "items": ["item3", "item4"],
    },
    "ord4": {
        "customer_id": "cust1",
        "date": "21-11-2025",
        "status": "Processing",
        "total": 270,
        "items": ["item1", "item2", "item3", "item4"],
    },
}
