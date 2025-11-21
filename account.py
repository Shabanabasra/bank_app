from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

users = {
    "shabana": {"pin": 151515, "balance": 80000},
    "Ahmed": {"pin": 6666, "balance": 0}
}

authenticated_users = set()

class AuthRequest(BaseModel):
    name: str
    pin_number: int

class MultiAuthRequest(BaseModel):
    users: List[AuthRequest]

class TransferRequest(BaseModel):
    sender_name: str
    recipient_name: str
    amount: int

@router.post("/authenticate")
def authenticate_user(data: AuthRequest):
    name = data.name
    pin = data.pin_number
    if name in users and users[name]["pin"] == pin:
        authenticated_users.add(name)
        return {"message": f"{name} authenticated", "balance": users[name]["balance"]}
    return {"error": "Invalid name or pin"}

@router.post("/authenticate-both")
def authenticate_both(data: MultiAuthRequest):
    authenticated = []
    for user in data.users:
        name = user.name
        pin = user.pin_number
        if name in users and users[name]["pin"] == pin:
            authenticated_users.add(name)
            authenticated.append({"name": name, "balance": users[name]["balance"]})
        else:
            return {"error": f"Invalid credentials for {name}"}
    return {"message": "All users authenticated", "authenticated": authenticated}

@router.post("/bank-transfer")
def bank_transfer(data: TransferRequest):
    sender = data.sender_name
    receiver = data.recipient_name
    amount = data.amount

    if sender not in authenticated_users:
        return {"error": "Sender not authenticated"}

    if sender not in users or receiver not in users:
        return {"error": "User not found"}

    if users[sender]["balance"] < amount:
        return {"error": "Insufficient funds"}

    users[sender]["balance"] -= amount
    users[receiver]["balance"] += amount

    return {
        "message": f"Transferred {amount} from {sender} to {receiver}",
        "sender_balance": users[sender]["balance"],
        "receiver_balance": users[receiver]["balance"]
    }

@router.get("/balance/{name}")
def get_user_balance(name: str):
    if name in users:
        return {"name": name, "balance": users[name]["balance"]}
    return {"error": "User not found"}

@router.get("/update-accounts")
def get_updated_accounts():
    return {
        "shabana": users["shabana"],
        "Ahmed": users["Ahmed"]
    }
