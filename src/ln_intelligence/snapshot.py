"""Preview-only canonical hash and compatibility barrier."""

import hashlib
import json
from . import CONTRACT


def strict_load(text: str):
    def unique(pairs):
        result = {}
        for key,value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result
    def reject(value):
        raise ValueError("binary floats and nonfinite values prohibited")
    return json.loads(text,object_pairs_hook=unique,parse_float=reject,parse_constant=reject)


def canonical(value):
    def validate(v):
        if isinstance(v,dict):
            if not all(isinstance(k,str) for k in v):
                raise ValueError("nonstring key")
            for item in v.values():
                validate(item)
        elif isinstance(v,list):
            for item in v:
                validate(item)
        elif v is not None and type(v) not in (str,int,bool):
            raise ValueError("unsupported canonical value")
    validate(value)
    return json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode("utf-8")


def freeze(payload: dict):
    if payload.get("schema_version") != CONTRACT:
        raise ValueError("only preview schema supported; LN-H/1.1 is not implemented")
    data = canonical(payload)
    return {"packet": strict_load(data.decode("utf-8")), "sha256": hashlib.sha256(data).hexdigest(),
            "serialization": "OFFLINE-PREVIEW-CANON/1"}


def verify(envelope):
    if not isinstance(envelope, dict) or envelope.get("serialization") != "OFFLINE-PREVIEW-CANON/1":
        return False
    try:
        packet = envelope["packet"]
        if not isinstance(packet, dict):
            return False
        return freeze(packet)["sha256"] == envelope.get("sha256")
    except (KeyError, ValueError, TypeError, RecursionError):
        return False


def production_render(envelope):
    raise PermissionError("matching LN-01/02/03 V1.2 and LN-05 P2 contracts required; no production renderer")
