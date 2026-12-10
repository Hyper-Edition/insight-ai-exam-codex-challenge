from django.conf import settings


def runtime_features(request):
    return {
        "require_face_login": settings.FACE_LOGIN_REQUIRED,
        "vision_features_enabled": settings.VISION_FEATURES_ENABLED,
    }
