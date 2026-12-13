"""Vulture whitelist: names that look unused but are required.

Each entry is a false positive; the reason is given next to it.
"""

_.Client  # public entry point, imported by tests (vulture does not scan tests)
_.get_account_manager  # public test hook of Client
_.ping  # abstract method of IAuthorizationSource and its ApiClient implementation
_.retry_count  # parameter fixed by the interface signature (pyrefly checks names)

# Public response singletons of OperationResponse, assigned after class definition
_.ACCOUNT_MANAGER_RESPONSE
_.NO_USER_INCORRECT_PASSWORD_RESPONSE
_.UNDEFINED_ERROR_RESPONSE
_.SUCCEED_RESPONSE
_.NO_MONEY_RESPONSE
_.ENCODING_ERROR_RESPONSE
_.ALREADY_INITIATED_RESPONSE
_.NULL_ARGUMENT_EXCEPTION