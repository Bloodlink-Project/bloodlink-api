from enum import Enum


class AccountType(str, Enum):
    BLOODBANK = "Bloodbank"
    HOSPITAL = "Hospital"
    DONOR = "Donor"


class Gender(str, Enum):
    MALE = "Male"
    FEMALE = "Female"


class BloodGroup(str, Enum):
    A_POSITIVE = "A+"
    A_NEGATIVE = "A-"
    B_POSITIVE = "B+"
    B_NEGATIVE = "B-"
    AB_POSITIVE = "AB+"
    AB_NEGATIVE = "AB-"
    O_POSITIVE = "O+"
    O_NEGATIVE = "O-"


class ComponentType(str, Enum):
    WHOLE_BLOOD = "Whole Blood"
    RBCs = "Packed Red Cells (RBCs)"
    FFP = "Plasma (FFP)"
    PLATELETS = "Platelets"
    CRYOPRECIPITATE = "Cryoprecipitate"
    WBCs = "Granulocytes (WBCs)"


class BloodRequestPriority(str, Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class HospitalAccountStatus(str, Enum):
    PENDING = "Pending"
    VERIFIED = "Verified"
    REJECTED = "Rejected"


class BloodUnitStatus(str, Enum):
    AVAILABLE = "Available"
    USED = "Used"
    DISCARDED = "Expired"


class BloodRequestStatus(str, Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    REJECTED = "Rejected"
    CANCELLED = "Cancelled"
    DISPATCHED = "Dispatched"
    FULFILLED = "Fulfilled"


class DonationStatus(str, Enum):
    STORED = "stored"
    TESTED = "tested"
    QUARANTINED = "quarantined"
    RESERVED = "reserved"
    TRANSFERRED = "transferred"
    USED = "used"
    EXPIRED = "expired"

class NotificatonStatus(str, Enum):
    PENDING = "Pending"
    SENT = "Sent"
    FAILED = "Failed"