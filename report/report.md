# Аналитический отчёт

## Структура отчёта

```
report/before      # ручной прогон анализаторов до исправлений
report/before-ci   # CI до исправлений
report/retort.md   # аналитичский отчёт (вы находитесь здесь)
```

## Исправления

### 1. IndentationError в AccountManager.py:117 (шаг: pytest, black, flake8 E999)

* Симптом (до): вывод pytest --collect-only 
```
============================================ ERRORS ============================================
________________ ERROR collecting tests/ru/hse/client/TestServerClientSystem.py ________________
.venv\Lib\site-packages\_pytest\python.py:520: in importtestmodule
    mod = import_path(
.venv\Lib\site-packages\_pytest\pathlib.py:584: in import_path
    importlib.import_module(module_name)
C:\Users\YOGA\AppData\Local\Programs\Python\Python314\Lib\importlib\__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1398: in _gcd_import
    ???
<frozen importlib._bootstrap>:1371: in _find_and_load
    ???
<frozen importlib._bootstrap>:1342: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:938: in _load_unlocked
    ???
.venv\Lib\site-packages\_pytest\assertion\rewrite.py:178: in exec_module
    exec(co, module.__dict__)
tests\ru\hse\client\TestServerClientSystem.py:9: in <module>
    from ru.hse.client.Client import Client
src\ru\hse\client\Client.py:3: in <module>
    from ru.hse.client.AccountManager import AccountManager
E     File "C:\Users\YOGA\OneDrive\Desktop\codes\all python codes\тестирование дз\testing_hw6\src\ru\hse\client\AccountManager.py", line 117
E       def call_login(self, login: str, password: str) -> OperationResponse:
E                                                                            ^
E   IndentationError: unindent does not match any outer indentation level
___________ ERROR collecting tests/ru/hse/client/TestServerlessAccountManagerAuth.py ___________
.venv\Lib\site-packages\_pytest\python.py:520: in importtestmodule
    mod = import_path(
.venv\Lib\site-packages\_pytest\pathlib.py:584: in import_path
    importlib.import_module(module_name)
C:\Users\YOGA\AppData\Local\Programs\Python\Python314\Lib\importlib\__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1398: in _gcd_import
    ???
<frozen importlib._bootstrap>:1371: in _find_and_load
    ???
<frozen importlib._bootstrap>:1342: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:938: in _load_unlocked
    ???
.venv\Lib\site-packages\_pytest\assertion\rewrite.py:178: in exec_module
    exec(co, module.__dict__)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:6: in <module>
    from ru.hse.client.AccountManager import AccountManager
E     File "C:\Users\YOGA\OneDrive\Desktop\codes\all python codes\тестирование дз\testing_hw6\src\ru\hse\client\AccountManager.py", line 117
E       def call_login(self, login: str, password: str) -> OperationResponse:
E                                                                            ^
E   IndentationError: unindent does not match any outer indentation level
_________ ERROR collecting tests/ru/hse/client/TestServerlessClientIntegrationAuth.py __________
.venv\Lib\site-packages\_pytest\python.py:520: in importtestmodule
    mod = import_path(
.venv\Lib\site-packages\_pytest\pathlib.py:584: in import_path
    importlib.import_module(module_name)
C:\Users\YOGA\AppData\Local\Programs\Python\Python314\Lib\importlib\__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1398: in _gcd_import
    ???
<frozen importlib._bootstrap>:1371: in _find_and_load
    ???
<frozen importlib._bootstrap>:1342: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:938: in _load_unlocked
    ???
.venv\Lib\site-packages\_pytest\assertion\rewrite.py:178: in exec_module
    exec(co, module.__dict__)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:8: in <module>
    from ru.hse.client.AccountManager import AccountManager
E     File "C:\Users\YOGA\OneDrive\Desktop\codes\all python codes\тестирование дз\testing_hw6\src\ru\hse\client\AccountManager.py", line 117
E       def call_login(self, login: str, password: str) -> OperationResponse:
E                                                                            ^
E   IndentationError: unindent does not match any outer indentation level
_________ ERROR collecting tests/ru/hse/client/TestServerlessClientIntegrationData.py __________
.venv\Lib\site-packages\_pytest\python.py:520: in importtestmodule
    mod = import_path(
.venv\Lib\site-packages\_pytest\pathlib.py:584: in import_path
    importlib.import_module(module_name)
C:\Users\YOGA\AppData\Local\Programs\Python\Python314\Lib\importlib\__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1398: in _gcd_import
    ???
<frozen importlib._bootstrap>:1371: in _find_and_load
    ???
<frozen importlib._bootstrap>:1342: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:938: in _load_unlocked
    ???
.venv\Lib\site-packages\_pytest\assertion\rewrite.py:178: in exec_module
    exec(co, module.__dict__)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:6: in <module>
    from ru.hse.client.Client import Client
src\ru\hse\client\Client.py:3: in <module>
    from ru.hse.client.AccountManager import AccountManager
E     File "C:\Users\YOGA\OneDrive\Desktop\codes\all python codes\тестирование дз\testing_hw6\src\ru\hse\client\AccountManager.py", line 117
E       def call_login(self, login: str, password: str) -> OperationResponse:
E                                                                            ^
E   IndentationError: unindent does not match any outer indentation level
=================================== short test summary info ====================================
ERROR tests/ru/hse/client/TestServerClientSystem.py
ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!
17 tests collected, 4 errors in 0.71s
```
* Причина: метод call_register на нулевом уровне отступа, класс «закрылся» раньше времени.
* Исправление: добавлен отступ в 4 пробела (diff !!!!).
* Влияние на функциональность: нет, меняется только структура класса. Метод теперь принадлежит AccountManager.
* Результат (после): 
```
$ python -m pytest --collect-only -q
tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_success
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_invalid_credentials
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_remote
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_local
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_success
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_remote
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_local
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_first
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_second
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_both
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_null_argument_first
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_null_argument_second
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_null_account
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_incorrect_session
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_no_source
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_success
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[2]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[11]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[5]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_source
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_money
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_success
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[2]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[11]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[5]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_no_source
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_success
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[2]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[11]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[5]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_account_get_login
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_correct_success
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[11]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[3]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[1]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_login_correct_success
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_login_already_logged
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_remote
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_local
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_logged_success
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[11]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[5]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_double_logout_logged_success
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_correct_success
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_local_not_logged_exceptions
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[2]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[11]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[5]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_success
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_get_balance_test_success
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_local_not_logged_exception
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_not_logged_exception_get_balance
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[2]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[11]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[5]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[2]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[11]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[5]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_no_money
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_successful
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_correct_balance_success
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_exception
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_get_balance
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[2]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[11]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[5]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[2]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5]

71 tests collected in 0.96s
(.venv) 
```