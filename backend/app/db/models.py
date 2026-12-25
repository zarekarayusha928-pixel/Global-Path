"""Central ORM metadata registry — import this module before Alembic autogenerate/create_all."""

from app.core.database import Base
from app.modules.applications.models import Application, Task
from app.modules.auth.models import (
    AuthToken,
    Permission,
    Role,
    RolePermission,
    User,
    UserRole,
    UserSession,
)
from app.modules.catalog.models import (
    City,
    Country,
    Course,
    Exam,
    ExamRequirement,
    Intake,
    SavedItem,
    Scholarship,
    ScholarshipEligibilityRule,
    University,
)
from app.modules.community.models import (
    ContentReport,
    Conversation,
    MentorProfile,
    MentorshipRequest,
    Message,
    UserBlock,
)
from app.modules.dashboard.models import FeedbackMessage
from app.modules.documents.models import ApplicationDocument, Document
from app.modules.finance.models import FinancialPlan, FinancialPlanItem, FxRate, ProofOfFundsRule
from app.modules.notifications.models import Notification
from app.modules.profile.models import (
    AcademicRecord,
    StudentExamRecord,
    StudentPreferredCountry,
    StudentProfile,
)
from app.modules.provenance.models import AdminAuditLog, DataSource, VerificationHistory
from app.modules.visa.models import (
    StudentVisaChecklistItem,
    VisaChecklistTemplate,
    VisaRequirement,
)

__all__ = [
    "Base",
    "User",
    "Role",
    "Permission",
    "RolePermission",
    "UserRole",
    "UserSession",
    "AuthToken",
    "Country",
    "City",
    "University",
    "Course",
    "Intake",
    "Scholarship",
    "ScholarshipEligibilityRule",
    "Exam",
    "ExamRequirement",
    "SavedItem",
    "StudentProfile",
    "StudentPreferredCountry",
    "AcademicRecord",
    "StudentExamRecord",
    "DataSource",
    "VerificationHistory",
    "AdminAuditLog",
    "FxRate",
    "ProofOfFundsRule",
    "FinancialPlan",
    "FinancialPlanItem",
    "Application",
    "Task",
    "Document",
    "ApplicationDocument",
    "VisaRequirement",
    "VisaChecklistTemplate",
    "StudentVisaChecklistItem",
    "MentorProfile",
    "MentorshipRequest",
    "Conversation",
    "Message",
    "UserBlock",
    "ContentReport",
    "Notification",
    "FeedbackMessage",
]
