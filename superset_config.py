from flask_appbuilder.security.manager import AUTH_OAUTH

SECRET_KEY = "change_me_now"

AUTH_TYPE = AUTH_OAUTH

CUSTOM_TEMPLATE_PATH = "/app/pythonpath/custom_templates"

OAUTH_PROVIDERS = [
    {
        "name": "azure",
        "icon": "fa-windows",
        "label": "logar com SSO",
        "token_key": "access_token",
        "remote_app": {
            "client_id": "YOUR_CLIENT_ID",
            "client_secret": "YOUR_CLIENT_SECRET",
            "api_base_url": "https://login.microsoftonline.com/YOUR_TENANT_ID/v2.0/",
            "access_token_url": "https://login.microsoftonline.com/YOUR_TENANT_ID/oauth2/v2.0/token",
            "authorize_url": "https://login.microsoftonline.com/YOUR_TENANT_ID/oauth2/v2.0/authorize",
            "client_kwargs": {
                "scope": "openid profile email"
            },
        },
    }
]
