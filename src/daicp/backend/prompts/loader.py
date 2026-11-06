"""Encrypt and load the DAICP system prompt using Fernet."""

import os
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken


class PromptLoader:
    """Manage encrypted system prompt resources."""

    def __init__(self) -> None:
        """Locate encrypted prompt resources and the private key."""
        self.path = Path(__file__).resolve().parent

        self.root = self.path.parents[3]

        self.key_path = self.root / ".secrets" / "prompt.key"
        self.encrypted_path = self.path / "system.enc"

    def load(self) -> bytes:
        """Read the plaintext prompt for initial encryption."""
        plaintext = (self.path / "system.txt").read_bytes()

        if not plaintext.strip():
            raise ValueError("System prompt cannot be empty.")

        return plaintext

    @staticmethod
    def save_file(path: Path, data: bytes) -> None:
        """Create a private file without overwriting existing files."""
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)

        try:
            with os.fdopen(fd, "wb") as file:
                file.write(data)
        except Exception:
            path.unlink(missing_ok=True)
            raise

    def encrypt(self) -> None:
        """Encrypt the plaintext prompt and store its key securely."""
        if self.encrypted_path.exists() or self.key_path.exists():
            raise FileExistsError(
                "Encrypted prompt or key already exists. "
                "Existing files will not be overwritten."
            )

        plaintext = self.load()

        key = Fernet.generate_key()
        encrypted = Fernet(key).encrypt(plaintext)

        self.key_path.parent.mkdir(parents=True, exist_ok=True)
        self.key_path.parent.chmod(0o700)

        self.save_file(self.key_path, key)

        try:
            self.save_file(self.encrypted_path, encrypted)

            if self.decrypt().encode("utf-8") != plaintext:
                raise RuntimeError("Encryption verification failed.")

            self.encrypted_path.chmod(0o400)

        except Exception:
            self.encrypted_path.unlink(missing_ok=True)
            self.key_path.unlink(missing_ok=True)
            raise

    def decrypt(self) -> str:
        """Decrypt and return the system prompt."""
        key = self.key_path.read_bytes()
        encrypted = self.encrypted_path.read_bytes()

        try:
            return Fernet(key).decrypt(encrypted).decode("utf-8")
        except (InvalidToken, ValueError, UnicodeDecodeError) as exc:
            raise RuntimeError("System prompt decryption failed.") from exc


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "action",
        choices=("encrypt", "verify"),
        default="verify",
        nargs="?",
    )
    args = parser.parse_args()

    loader = PromptLoader()

    if args.action == "encrypt":
        loader.encrypt()
        print("System prompt encrypted successfully.")
    else:
        system = loader.decrypt()
        print("Decryption successful.")
        print(f"Prompt size: {len(system.encode('utf-8'))} bytes")