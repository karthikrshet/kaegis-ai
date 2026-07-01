import uuid
from typing import Any

from pydantic import BaseModel


class SCIMUserCreate(BaseModel):
    userName: str
    name: dict[str, str]
    emails: list[dict[str, Any]]
    active: bool = True


class SCIMProvisioningService:
    async def create_scim_user(self, payload: SCIMUserCreate) -> dict[str, Any]:
        """SCIM 2.0 User Creation endpoint for Okta & Azure AD deprovisioning/provisioning."""
        user_id = f"scim_usr_{uuid.uuid4().hex[:8]}"
        payload.emails[0].get("value") if payload.emails else payload.userName
        f"{payload.name.get('givenName', '')} {payload.name.get('familyName', '')}".strip()

        return {
            "schemas": ["urn:ietf:params:scim:schemas:core:2.0:User"],
            "id": user_id,
            "userName": payload.userName,
            "name": payload.name,
            "emails": payload.emails,
            "active": payload.active,
            "meta": {
                "resourceType": "User",
                "location": f"/api/v1/scim/v2/Users/{user_id}",
            },
        }


scim_service = SCIMProvisioningService()
