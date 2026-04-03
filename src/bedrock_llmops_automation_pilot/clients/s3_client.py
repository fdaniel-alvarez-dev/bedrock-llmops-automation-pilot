from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..errors import DependencyError


@dataclass(frozen=True)
class S3ObjectRef:
    bucket: str
    key: str


class S3Client:
    def __init__(self, *, region: str) -> None:
        self._client = self._build_client(region=region)

    def _build_client(self, *, region: str) -> Any:
        try:
            import boto3  # type: ignore
        except Exception as exc:  # pragma: no cover
            raise DependencyError("boto3 is required for S3 usage") from exc
        return boto3.client("s3", region_name=region)

    def get_text(self, ref: S3ObjectRef) -> str:
        _ = ref
        raise NotImplementedError("TODO: implement object download and text extraction")

