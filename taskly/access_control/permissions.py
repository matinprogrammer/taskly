from enum import Enum


class ActionTag(str, Enum):
    ADD = "add"
    EDIT = "edit"
    DELETE = "delete"
    VIEW = "view"


class AreaTag(str, Enum):
    LOCAL = "local"
    TREE = "tree"
    GLOBAL = "global"


class AppTag(str, Enum):
    ACCOUNTS = "accounts"
    PLANS_DEPARTMENT = "plans_department"
    PLANS_USER = "plans_user"


class PermissionTag:
    ACTIONS = ActionTag
    AREA = AreaTag
    APP = AppTag
    NULL = None