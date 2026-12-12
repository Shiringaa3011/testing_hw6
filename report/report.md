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
* Исправление: добавлен отступ в 4 пробела
```
@@ -94,7 +94,7 @@ class AccountManager:
                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
             return None
 
-def call_register(self, login: str, password: str) -> OperationResponse:
+    def call_register(self, login: str, password: str) -> OperationResponse:
         assert self.server_auth_data is not None
         response = self.server_auth_data.register(login, password)
         if response.code == OperationResponse.SUCCEED:
```
* Влияние на функциональность: нет, меняется только структура класса. Метод теперь принадлежит AccountManager.
* Результат (после): 
```
$ python -m pytest --collect-only -q
tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
tests/ru/hse/client/TestServerlessAccountManagerAuth.
<...>
py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5]

71 tests collected in 0.96s
(.venv) 
```


