from django.contrib.auth.apps import AuthConfig
from django.core import checks
from django.db.models.query_utils import DeferredAttribute


class MongoAuthConfig(AuthConfig):
    """
    MongoDB workaround:
    Skip default create_permissions post_migrate hook that currently crashes.
    """

    def ready(self):
        from django.contrib.auth import get_user_model
        from django.contrib.auth.checks import (
            check_middleware,
            check_models_permissions,
            check_user_model,
        )
        from django.contrib.auth.signals import user_logged_in

        last_login_field = getattr(get_user_model(), "last_login", None)
        if isinstance(last_login_field, DeferredAttribute):
            from django.contrib.auth.models import update_last_login

            user_logged_in.connect(update_last_login, dispatch_uid="update_last_login")
        checks.register(check_user_model, checks.Tags.models)
        checks.register(check_models_permissions, checks.Tags.models)
        checks.register(check_middleware)
