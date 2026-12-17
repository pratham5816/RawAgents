
def get_orders(order_id: str):
    orders = {
        "ORD101": "SHIPPED",
        "ORD102": "PROCESSING",
        "ORD103": "DELIVERED"
    }
    return orders.get(order_id, "ORDER_NOT_FOUND")


available_tools = {
    "get_order_status": get_orders
}


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Get the status of an order",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "Unique order ID"
                    }
                },
                "required": ["order_id"]
            }
        }
    }
]

