from enum import Enum


class UserRole(Enum):
    ADMIN = "admin"
    CUSTOMER = "customer"


class OrderStatus(Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class PaymentStatus(Enum):
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"
    REFUNDED = "refunded"


class PaymentMethod(Enum):
    COD = "cod"
    CARD = "card"
    UPI = "upi"
    NETBANKING = "netbanking"

class AddressType(Enum):
    HOME = "home"
    OFFICE = "office"
    OTHER = "other"
    
class DiscountType(Enum):
    PERCENTAGE = "percentage"
    FIXED = "fixed"