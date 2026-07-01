from typing import Any

from fastapi import APIRouter, Header, HTTPException, status

from services.identity.scim import SCIMUserCreate, scim_service
from services.identity.sso import SAMLAssertion, identity_service

router = APIRouter(prefix="/identity", tags=["Enterprise Identity & SSO"])


@router.post("/sso/saml/consume")
async def consume_saml_assertion(assertion: SAMLAssertion) -> dict[str, Any]:
    """Process SAML 2.0 Single Sign-On assertion from Okta, Azure AD, Auth0, or Keycloak."""
    return await identity_service.process_saml_assertion(assertion)


@router.post("/passkeys/verify")
async def verify_hardware_passkey(credential_id: str, client_data_json: str) -> dict[str, Any]:
    """Verify WebAuthn hardware passkey or FIDO2 key."""
    return await identity_service.verify_passkey(credential_id, client_data_json)


@router.post("/scim/v2/Users")
async def scim_create_user(
    user_payload: SCIMUserCreate,
    authorization: str = Header(..., alias="Authorization"),
) -> dict[str, Any]:
    """SCIM 2.0 User Provisioning endpoint for Azure AD / Okta automated user management."""
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid SCIM token")
    return await scim_service.create_scim_user(user_payload)
