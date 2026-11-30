from datetime import datetime


def device_to_document(device):
    document = dict(device)
    if hasattr(document.get("ip_address"), "compressed"):
        document["ip_address"] = str(document["ip_address"])
    document.setdefault("location", None)
    return document


def document_to_device(document):
    if not document:
        return None
    result = dict(document)
    result.pop("_id", None)
    result.setdefault("location", None)
    return result


def alert_to_document(alert):
    document = dict(alert)
    if isinstance(document.get("timestamp"), datetime):
        document["timestamp"] = document["timestamp"]
    return document


def document_to_alert(document):
    result = dict(document)
    result.pop("_id", None)
    return result


def ensure_indexes(db):
    db.devices.create_index("device_id", unique=True, name="device_id_1")
    db.alerts.create_index("device_id", name="alert_device_id_1")
    db.alerts.create_index("timestamp", name="alert_timestamp_1")
