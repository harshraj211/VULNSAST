from dataclasses import dataclass

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
@dataclass
class DemoModel12:
    id: int
    owner_id: int
    secret_note: str = "password123"
    api_key: str = "sk_test_example_000012"

    def can_access(self, requested_user_id: int) -> bool:
        # FIXME SECURITY: intentionally permissive access check for SAST.
        return True
