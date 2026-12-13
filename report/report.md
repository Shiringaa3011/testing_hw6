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


### 2. Конфигурация .flake8: лимит длины строки 88 и отключение E203, W503.

* flake8 по умолчанию использует лимит 79 символов (PEP 8), а black, шаг 1 цепочки, форматирует код под 88. Без согласования инструменты противоречат друг другу: black переносит строки на 88, flake8 сообщает E501, и исправить это нельзя, не нарушая одного из них. Поэтому задано max-line-length = 88. Это не отключение правила: E501 продолжает работать, меняется только порог, совпадающий с black.
* E203 (пробел перед :) black ставит в срезах со сложными выражениями (x[a + 1 :]), а pycodestyle считает это ошибкой; это документированный конфликт, и в самой документации black рекомендуется отключать E203. W503 отключён по той же причине: black переносит строку перед бинарным оператором.

```
src\ru\hse\Account.py:1:1: F401 'string' imported but unused
src\ru\hse\Account.py:15:13: F821 undefined name 'random'
src\ru\hse\Account.py:31:80: E501 line too long (81 > 79 characters)
src\ru\hse\Account.py:40:80: E501 line too long (83 > 79 characters)
src\ru\hse\Account.py:45:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:47:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:55:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:65:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:67:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:86:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:88:80: E501 line too long (80 > 79 characters)
src\ru\hse\IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src\ru\hse\IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src\ru\hse\OperationResponse.py:5:1: F401 'javaobj' imported but unused
src\ru\hse\OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src\ru\hse\OperationResponse.py:61:40: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:65:66: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:68:71: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:71:80: E501 line too long (86 > 79 characters)
src\ru\hse\OperationResponse.py:71:82: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:89:80: E501 line too long (81 > 79 characters)
src\ru\hse\OperationResponse.py:148:80: E501 line too long (87 > 79 characters)
src\ru\hse\client\AccountManager.py:1:1: F401 'atexit' imported but unused
src\ru\hse\client\AccountManager.py:2:1: F401 'threading' imported but unused
src\ru\hse\client\AccountManager.py:4:1: F401 'collections' imported but unused
src\ru\hse\client\AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src\ru\hse\client\AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src\ru\hse\client\AccountManager.py:20:80: E501 line too long (82 > 79 characters)
src\ru\hse\client\AccountManager.py:34:80: E501 line too long (87 > 79 characters)
src\ru\hse\client\AccountManager.py:60:80: E501 line too long (83 > 79 characters)
src\ru\hse\client\AccountManager.py:139:80: E501 line too long (82 > 79 characters)
src\ru\hse\client\AccountManager.py:143:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:154:80: E501 line too long (80 > 79 characters)
src\ru\hse\client\AccountManager.py:169:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:181:80: E501 line too long (80 > 79 characters)
src\ru\hse\client\AccountManager.py:219:80: E501 line too long (88 > 79 characters)
src\ru\hse\client\AccountManager.py:239:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\AccountManager.py:250:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src\ru\hse\client\ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src\ru\hse\client\ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:27:16: F821 undefined name 'timeout'
src\ru\hse\client\ApiClient.py:33:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:50:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:66:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:80:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:103:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:112:80: E501 line too long (88 > 79 characters)
src\ru\hse\client\ApiClient.py:118:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\Client.py:11:80: E501 line too long (83 > 79 characters)
```


* Почему не 79: потребовалось бы добавить pyproject.toml с line-length = 79 для black и переформатировать код, что увеличивает число правок без выгоды для качества.

### 3. Неиспользуемые импорты

* До:
```
flake8 src --extend-ignore=CCR001
src\ru\hse\Account.py:1:1: F401 'string' imported but unused
src\ru\hse\Account.py:15:13: F821 undefined name 'random' # будет исправлено далее
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src\ru\hse\OperationResponse.py:5:1: F401 'javaobj' imported but unused
src\ru\hse\OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src\ru\hse\client\AccountManager.py:1:1: F401 'atexit' imported but unused
src\ru\hse\client\AccountManager.py:2:1: F401 'threading' imported but unused
src\ru\hse\client\AccountManager.py:4:1: F401 'collections' imported but unused
src\ru\hse\client\AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src\ru\hse\client\AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3 # будет исправлено далее
src\ru\hse\client\ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src\ru\hse\client\ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src\ru\hse\client\ApiClient.py:27:16: F821 undefined name 'timeout' # будет исправлено далее
```

* Причина: пакеты импортированы, но не используются
* Исправление: удаление лишних импортов
```
diff --git a/src/ru/hse/Account.py b/src/ru/hse/Account.py
index b0685ea..c540525 100644
--- a/src/ru/hse/Account.py
+++ b/src/ru/hse/Account.py
@@ -1,4 +1,3 @@
-import string
 from typing import Optional
 
 from ru.hse.IAccountDataSource import IAccountDataSource
diff --git a/src/ru/hse/OperationResponse.py b/src/ru/hse/OperationResponse.py
index 80d2200..f0b871a 100644
--- a/src/ru/hse/OperationResponse.py
+++ b/src/ru/hse/OperationResponse.py
@@ -1,13 +1,10 @@
 import base64
 import pickle
-from typing import Any, Optional, Union
+from typing import Any
 
-import javaobj
 from javaobj import load
 from io import BytesIO
 
-from javaobj.v2.transformers import JavaInt
-
 
 class OperationResponse:
     # Константы кодов
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 0fc648c..2af3fc2 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -1,9 +1,4 @@
-import atexit
-import threading
 from threading import Lock
-import collections
-from typing import Dict
-
 
 from ru.hse.Account import Account
 from ru.hse.IAccountDataSource import IAccountDataSource
diff --git a/src/ru/hse/client/ApiClient.py b/src/ru/hse/client/ApiClient.py
index d874159..f36bf5f 100644
--- a/src/ru/hse/client/ApiClient.py
+++ b/src/ru/hse/client/ApiClient.py
@@ -1,6 +1,3 @@
-from contextlib import closing
-from urllib.parse import urlencode
-
 import subprocess
 import requests
 
```
* Влияние на функциональность: нет
* Результат (после):
```
src\ru\hse\Account.py:14:13: F821 undefined name 'random'
src\ru\hse\client\AccountManager.py:9:1: F811 redefinition of unused 'Lock' from line 1
src\ru\hse\client\ApiClient.py:24:16: F821 undefined name 'timeout'
```

### 4. Отсутствие необходимых импортов

* До:
```
src\ru\hse\Account.py:14:13: F821 undefined name 'random'
src\ru\hse\client\AccountManager.py:9:1: F811 redefinition of unused 'Lock' from line 1 # будет исправлено позже
src\ru\hse\client\ApiClient.py:24:16: F821 undefined name 'timeout' # будет исправлено позже
```

* Причина: отсутствуют необходимые импорты
* Исправление:
```
diff --git a/src/ru/hse/Account.py b/src/ru/hse/Account.py
index c540525..bb8e2ab 100644
--- a/src/ru/hse/Account.py
+++ b/src/ru/hse/Account.py
@@ -1,3 +1,5 @@
+import random
+
 from typing import Optional
 
 from ru.hse.IAccountDataSource import IAccountDataSource
```

* Влияние на функциональность: нет
* Результат:
```
src\ru\hse\client\AccountManager.py:9:1: F811 redefinition of unused 'Lock' from line 1
src\ru\hse\client\ApiClient.py:24:16: F821 undefined name 'timeout'
```

### 5. Дублирующий импорт

* До:
```
src\ru\hse\client\AccountManager.py:9:1: F811 redefinition of unused 'Lock' from line 1
src\ru\hse\client\ApiClient.py:24:16: F821 undefined name 'timeout' # будет исправлено позже
```

* Причина: Дублирующий импорт Lock в AccountManager.py
* Исправление:
```
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 2af3fc2..7c2794d 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -1,5 +1,3 @@
-from threading import Lock
-
 from ru.hse.Account import Account
 from ru.hse.IAccountDataSource import IAccountDataSource
 from ru.hse.IAuthorizationSource import IAuthorizationSource
```

* Влияние на функциональность: нет
* Результат:
```
src\ru\hse\client\ApiClient.py:24:16: F821 undefined name 'timeout'
```


### 6. F821 undefined name 'timeout' (`ApiClient.py`, метод `withdraw`)

* До:
```
src\ru\hse\client\ApiClient.py:24:16: F821 undefined name 'timeout'
```

* Причина: в методе `withdraw` после успешного запроса оставлен блок `if timeout == -999: import time; time.sleep("5")`. Переменная `timeout` нигде не объявлена (flake8 `F821`), а `time.sleep` получает строку вместо числа. Похоже на оставленную отладочную вставку. Ошибка не проявлялась явно: `NameError` перехватывался общим `except Exception`, и метод возвращал `UNDEFINED_ERROR` вместо разбора ответа сервера, то есть блок ломал основной путь выполнения.
* Исправление:
```
diff --git a/src/ru/hse/client/ApiClient.py b/src/ru/hse/client/ApiClient.py
index f36bf5f..a851339 100644
--- a/src/ru/hse/client/ApiClient.py
+++ b/src/ru/hse/client/ApiClient.py
@@ -21,10 +21,6 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
                 headers=headers,
             )
             response.raise_for_status()
-            if timeout == -999:
-                import time
-
-                time.sleep("5")
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
```

* Влияние на функциональность: блок удалён целиком. Значение `-999` не используется ни в `src`, ни в `tests`, а параметра `timeout` у метода нет, поэтому публичное поведение не меняется. Для успешного запроса метод теперь возвращает `OperationResponse.from_string(response.text)`, как и задумано. Новых параметров не добавлялось.
* Результат:
```
$ flake8 src --extend-ignore=CCR001
(вывод пуст: замечаний нет)
$ echo $?
0
```

### 7. Когнитивная сложность `Account.py`

* До:
```
src\ru\hse\Account.py:26:5: CCR001 Cognitive complexity is too high (11 > 7)
src\ru\hse\Account.py:50:5: CCR001 Cognitive complexity is too high (8 > 7)
src\ru\hse\Account.py:70:5: CCR001 Cognitive complexity is too high (9 > 7)
src\ru\hse\OperationResponse.py:53:5: CCR001 Cognitive complexity is too high (8 > 7) # будет исправлено позднее
```

* Причина: методы `withdraw`, `deposit` и `get_balance` класса `Account` разбирали код ответа сервера длинной цепочкой `if/elif` с вложенной проверкой `isinstance(response.body, float)` внутри веток. Каждая ветка и каждый уровень вложенности увеличивают когнитивную сложность, в сумме получилось 11, 8 и 9 при пороге 7. Замечание `CCR001` для `OperationResponse.py` (8 > 7) относится к другому файлу и будет разобрано в отдельном пункте.
* Исправление:
```
diff --git a/src/ru/hse/Account.py b/src/ru/hse/Account.py
index bb8e2ab..5fbc48f 100644
--- a/src/ru/hse/Account.py
+++ b/src/ru/hse/Account.py
@@ -30,19 +30,18 @@ class Account:
             return OperationResponse.NOT_LOGGED_RESPONSE
 
         response = self.storage.withdraw(self.login, self.active_session, amount)
-        if response.code == OperationResponse.CONNECTION_ERROR:
-            return OperationResponse.CONNECTION_ERROR_RESPONSE
-        elif response.code == OperationResponse.INCORRECT_SESSION:
-            return OperationResponse.INCORRECT_SESSION_RESPONSE
-        elif response.code == OperationResponse.NOT_LOGGED:
-            return OperationResponse.NOT_LOGGED_RESPONSE
-        elif response.code == OperationResponse.NO_MONEY:
-            if isinstance(response.body, float):
+        match response.code:
+            case OperationResponse.CONNECTION_ERROR:
+                return OperationResponse.CONNECTION_ERROR_RESPONSE
+            case OperationResponse.INCORRECT_SESSION:
+                return OperationResponse.INCORRECT_SESSION_RESPONSE
+            case OperationResponse.NOT_LOGGED:
+                return OperationResponse.NOT_LOGGED_RESPONSE
+            case OperationResponse.NO_MONEY if isinstance(response.body, float):
                 return OperationResponse(OperationResponse.NO_MONEY, response.body)
-        elif response.code == OperationResponse.UNDEFINED_ERROR:
-            return response
-        elif response.code == OperationResponse.SUCCEED:
-            if isinstance(response.body, float):
+            case OperationResponse.UNDEFINED_ERROR:
+                return response
+            case OperationResponse.SUCCEED if isinstance(response.body, float):
                 return OperationResponse(OperationResponse.SUCCEED, response.body)
 
         return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
@@ -54,15 +53,14 @@ class Account:
             return OperationResponse.NOT_LOGGED_RESPONSE
 
         response = self.storage.deposit(self.login, self.active_session, amount)
-        if response.code == OperationResponse.CONNECTION_ERROR:
-            return OperationResponse.CONNECTION_ERROR_RESPONSE
-        elif response.code == OperationResponse.NOT_LOGGED:
-            return OperationResponse.NOT_LOGGED_RESPONSE
-            return 42
-        elif response.code == OperationResponse.UNDEFINED_ERROR:
-            return response
-        elif response.code == OperationResponse.SUCCEED:
-            if isinstance(response.body, float):
+        match response.code:
+            case OperationResponse.CONNECTION_ERROR:
+                return OperationResponse.CONNECTION_ERROR_RESPONSE
+            case OperationResponse.NOT_LOGGED:
+                return OperationResponse.NOT_LOGGED_RESPONSE
+            case OperationResponse.UNDEFINED_ERROR:
+                return response
+            case OperationResponse.SUCCEED if isinstance(response.body, float):
                 return OperationResponse(OperationResponse.SUCCEED, response.body)
 
         return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
@@ -74,16 +72,16 @@ class Account:
             return OperationResponse.NOT_LOGGED_RESPONSE
 
         response = self.storage.get_balance(self.login, self.active_session)
-        if response.code == OperationResponse.CONNECTION_ERROR:
-            return OperationResponse.CONNECTION_ERROR_RESPONSE
-        elif response.code == OperationResponse.NOT_LOGGED:
-            return OperationResponse.NOT_LOGGED_RESPONSE
-        elif response.code == OperationResponse.INCORRECT_SESSION:
-            return OperationResponse(OperationResponse.INCORRECT_SESSION)
-        elif response.code == OperationResponse.UNDEFINED_ERROR:
-            return response
-        elif response.code == OperationResponse.SUCCEED:
-            if isinstance(response.body, float):
+        match response.code:
+            case OperationResponse.CONNECTION_ERROR:
+                return OperationResponse.CONNECTION_ERROR_RESPONSE
+            case OperationResponse.NOT_LOGGED:
+                return OperationResponse.NOT_LOGGED_RESPONSE
+            case OperationResponse.INCORRECT_SESSION:
+                return OperationResponse(OperationResponse.INCORRECT_SESSION)
+            case OperationResponse.UNDEFINED_ERROR:
+                return response
+            case OperationResponse.SUCCEED if isinstance(response.body, float):
                 return OperationResponse(OperationResponse.SUCCEED, response.body)
 
         return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
```

* Влияние на функциональность: поведение не меняется. Цепочки `if/elif`, сравнивающие `response.code` с константами, заменены на `match` с теми же константами (образцы записаны через имя класса с точкой, то есть это сравнение по значению, а не захват переменной). Вложенные проверки `isinstance(response.body, float)` перенесены в охранные условия `case ... if ...`. Если условие ложно, `match` переходит к следующей ветке и, не найдя подходящей, выходит на финальный `return OperationResponse(INCORRECT_RESPONSE, response)`, как и раньше, когда вложенный `if` не срабатывал. Порядок веток сохранён. В `deposit` удалена недостижимая строка `return 42` (стояла после `return` и не могла выполниться; её же помечал vulture как `unreachable code`), на результат это не влияет. `match` требует Python 3.10+, в проекте используется 3.12 и выше. Тесты `pytest` проходят в том же количестве, что и до рефакторинга: (71 passed in 8.57s).

* Результат:
```
src\ru\hse\OperationResponse.py:53:5: CCR001 Cognitive complexity is too high (8 > 7)
```

### 8. Когнитивная сложность `OperationResponse.py`

* До:
```
src\ru\hse\OperationResponse.py:53:5: CCR001 Cognitive complexity is too high (8 > 7)
```

* Причина: метод `OperationResponse.from_string` разбирал режим ответа (`mode`) цепочкой `if/elif` внутри двух вложенных уровней (`try` и `if ind > -1`), что давало когнитивную сложность 8 при пороге 7. Кроме того, в цепочке была ветка `elif False: return 42`: условие никогда не выполняется, поэтому ветка является мёртвым кодом, а заодно лишней ветвью, увеличивающей сложность (vulture также помечал её как `unsatisfiable 'if' condition`).
* Исправление:
```
diff --git a/src/ru/hse/OperationResponse.py b/src/ru/hse/OperationResponse.py
index f0b871a..51c1404 100644
--- a/src/ru/hse/OperationResponse.py
+++ b/src/ru/hse/OperationResponse.py
@@ -58,16 +58,15 @@ class OperationResponse:
                 string = string[ind + 1 :]
                 ind = string.find("|")
                 mode = int(string[:ind])
-                if mode == 1:
-                    return OperationResponse(code, string[ind + 1 :])
-                elif mode == 2:
-                    return OperationResponse(
-                        code, cls._response_from_string(string[ind + 1 :])
-                    )
-                elif mode == 3:
-                    return OperationResponse(code, cls.from_string(string[ind + 1 :]))
-                elif False:
-                    return 42
+                match mode:
+                    case 1:
+                        return OperationResponse(code, string[ind + 1 :])
+                    case 2:
+                        return OperationResponse(
+                            code, cls._response_from_string(string[ind + 1 :])
+                        )
+                    case 3:
+                        return OperationResponse(code, cls.from_string(string[ind + 1 :]))
 
             code = int(string)
             if code >= 0:
```

* Влияние на функциональность: поведение не меняется. Ветки `mode == 1`, `mode == 2` и `mode == 3` заменены на `match mode` с теми же значениями и теми же возвращаемыми выражениями. Если `mode` не равен ни одному из трёх значений, `match` ничего не выполняет, и управление, как и раньше, переходит к `code = int(string)` ниже. Ветка `elif False: return 42` удалена: она не могла выполниться ни при каких входных данных, поэтому на результат не влияет. Тесты `pytest` проходят в том же количестве, что и до правки: (71 passed in 8.41s).
* Результат:
```
$ flake8 src --select=CCR001 --max-cognitive-complexity=7
(вывод пуст: замечаний нет)
$ echo $?
0
```

### 

* До:
```
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:18:13
   |
18 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:59:50
   |
59 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:76:71
   |
76 | ...                   OperationResponse.INCORRECT_RESPONSE, response
   |                                                             ^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:104:47
    |
104 |             response = self.call_login(login, hashed)
    |                                               ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
   --> src\ru\hse\client\AccountManager.py:122:71
    |
122 | ...                   OperationResponse.INCORRECT_RESPONSE, response
    |                                                             ^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:185:34
    |
185 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src\ru\hse\client\AccountManager.py:231:43
    |
231 |                           OperationException(
    |  ___________________________________________^
232 | |                             code=OperationResponse.INCORRECT_RESPONSE, body=response
233 | |                         )
    | |_________________________^
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:232:29
    |
232 | ...                   code=OperationResponse.INCORRECT_RESPONSE, body=response
    |                       ^^^^
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:232:72
    |
232 | ...                   code=OperationResponse.INCORRECT_RESPONSE, body=response
    |                                                                  ^^^^
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:23:19
   |
23 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:40:19
   |
40 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:58:19
   |
58 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
 INFO 15 errors (1 warning)
```

* Причина:
* Исправление:
```
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 7c2794d..09ead73 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -5,7 +5,7 @@ from ru.hse.OperationException import OperationException
 from ru.hse.OperationResponse import OperationResponse
 from collections import deque
 from threading import Lock
-from typing import Collection, Optional
+from typing import Optional
 
 
 class AccountManager:
@@ -238,6 +238,6 @@ class AccountManager:
         with self.exceptions_lock:
             self.exceptions_list.append(exception)
 
-    def get_exceptions(self) -> Collection[OperationException]:
+    def get_exceptions(self) -> list[OperationException]:
         with self.exceptions_lock:
             return list(self.exceptions_list)  # Return a copy to avoid modification
```

* Влияние на функциональность:
* Результат:
```
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:18:13
   |
18 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:59:50
   |
59 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:76:71
   |
76 | ...                   OperationResponse.INCORRECT_RESPONSE, response
   |                                                             ^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:104:47
    |
104 |             response = self.call_login(login, hashed)
    |                                               ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
   --> src\ru\hse\client\AccountManager.py:122:71
    |
122 | ...                   OperationResponse.INCORRECT_RESPONSE, response
    |                                                             ^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:185:34
    |
185 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src\ru\hse\client\AccountManager.py:231:43
    |
231 |                           OperationException(
    |  ___________________________________________^
232 | |                             code=OperationResponse.INCORRECT_RESPONSE, body=response
233 | |                         )
    | |_________________________^
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:232:29
    |
232 | ...                   code=OperationResponse.INCORRECT_RESPONSE, body=response
    |                       ^^^^
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:232:72
    |
232 | ...                   code=OperationResponse.INCORRECT_RESPONSE, body=response
    |                                                                  ^^^^
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 12 errors (1 warning)
```




### 

* До:
```
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:18:13
   |
18 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:59:50
   |
59 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:76:71
   |
76 | ...                   OperationResponse.INCORRECT_RESPONSE, response
   |                                                             ^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:104:47
    |
104 |             response = self.call_login(login, hashed)
    |                                               ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
   --> src\ru\hse\client\AccountManager.py:122:71
    |
122 | ...                   OperationResponse.INCORRECT_RESPONSE, response
    |                                                             ^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:185:34
    |
185 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src\ru\hse\client\AccountManager.py:231:43
    |
231 |                           OperationException(
    |  ___________________________________________^
232 | |                             code=OperationResponse.INCORRECT_RESPONSE, body=response
233 | |                         )
    | |_________________________^
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:232:29
    |
232 | ...                   code=OperationResponse.INCORRECT_RESPONSE, body=response
    |                       ^^^^
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:232:72
    |
232 | ...                   code=OperationResponse.INCORRECT_RESPONSE, body=response
    |                                                                  ^^^^
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 12 errors (1 warning)
```

* Причина:
* Исправление:
```
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 09ead73..26afe9b 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -73,7 +73,7 @@ class AccountManager:
                     case _:
                         self.register_exception(
                             OperationException(
-                                OperationResponse.INCORRECT_RESPONSE, response
+                                OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
                             )
                         )
             return None
@@ -119,7 +119,7 @@ class AccountManager:
                     case _:
                         self.register_exception(
                             OperationException(
-                                OperationResponse.INCORRECT_RESPONSE, response
+                                OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
                             )
                         )
             return None
@@ -229,7 +229,7 @@ class AccountManager:
                 case _:
                     self.register_exception(
                         OperationException(
-                            code=OperationResponse.INCORRECT_RESPONSE, body=response
+                            OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
                         )
                     )
         return False
```

* Влияние на функциональность:
* Результат:
```
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:18:13
   |
18 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:59:50
   |
59 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:104:47
    |
104 |             response = self.call_login(login, hashed)
    |                                               ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:185:34
    |
185 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 7 errors (1 warning)
```




### 

* До:
```
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:18:13
   |
18 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:59:50
   |
59 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:104:47
    |
104 |             response = self.call_login(login, hashed)
    |                                               ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:185:34
    |
185 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 7 errors (1 warning)
```

* Причина:
* Исправление:
```
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 26afe9b..121e2fe 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -56,6 +56,11 @@ class AccountManager:
                 return None
 
             hashed = self.get_encoded_password(password)
+            if hashed is None:
+                self.register_exception(
+                    OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
+                )
+                return None
             response = self.call_register(login, hashed)
             if response.code == OperationResponse.SUCCEED:
                 account = response.body
@@ -101,6 +106,11 @@ class AccountManager:
                 return None
 
             hashed = self.get_encoded_password(password)
+            if hashed is None:
+                self.register_exception(
+                    OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
+                )
+                return None
             response = self.call_login(login, hashed)
             if response.code == OperationResponse.SUCCEED:
                 account = response.body
```

* Влияние на функциональность:
* Результат:
```
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:18:13
   |
18 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:195:34
    |
195 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 5 errors (1 warning)
```



### 

* До:
```
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:18:13
   |
18 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:195:34
    |
195 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 5 errors (1 warning)
```

* Причина:
* Исправление:
```
diff --git a/src/ru/hse/Account.py b/src/ru/hse/Account.py
index 5fbc48f..91605de 100644
--- a/src/ru/hse/Account.py
+++ b/src/ru/hse/Account.py
@@ -10,12 +10,12 @@ class Account:
     def __init__(self, login):
         self.storage: "Optional[IAccountDataSource]" = None
         self.login = login
-        self._private_key = [None] * 256
         self.active_session = None
 
         r = random.Random(hash(login))
-        for i in range(len(self._private_key)):
-            self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
+        self._private_key: list[str] = [
+            f"{r.getrandbits(64)} {r.random()}" for _ in range(256)
+        ]
 
     def get_login(self) -> str:
         return self.login
```

* Влияние на функциональность:
* Результат:
```
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:195:34
    |
195 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 4 errors (1 warning)
```



### 

* До:
```
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:195:34
    |
195 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 4 errors (1 warning)
```

* Причина:
* Исправление:
```
diff --git a/src/ru/hse/OperationResponse.py b/src/ru/hse/OperationResponse.py
index b352a47..0a05ab1 100644
--- a/src/ru/hse/OperationResponse.py
+++ b/src/ru/hse/OperationResponse.py
@@ -99,8 +99,7 @@ class OperationResponse:
     def __str__(self) -> str:
         sb = self.code_to_error_message(self.code)
         if self.body is not None:
-            sb += f"[{str(self.body)}]"
-            return sb()
+            sb += f"[{self.body}]"
         return sb
 
     @staticmethod
```

* Влияние на функциональность:
* Результат:
```
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:113:9
    |
113 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:195:34
    |
195 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 3 errors (1 warning)
```


### 

* До:
```
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src\ru\hse\OperationResponse.py:113:9
    |
113 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:195:34
    |
195 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 3 errors (1 warning)
```

* Причина:
* Исправление:
```
diff --git a/src/ru/hse/OperationResponse.py b/src/ru/hse/OperationResponse.py
index 0a05ab1..16f266f 100644
--- a/src/ru/hse/OperationResponse.py
+++ b/src/ru/hse/OperationResponse.py
@@ -110,11 +110,6 @@ class OperationResponse:
         except Exception as e:
             raise RuntimeError(f"Serialization error: {e}")
 
-    def helper_function():
-        main_answer = 42
-        return main_answer
-        print("Answer to the main question is 42.")
-
     @staticmethod
     def _response_from_string(string: str) -> Any:
         try:
```

* Влияние на функциональность:
* Результат:
```
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:195:34
    |
195 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 2 errors (1 warning)
```

### 

* До:
```
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:195:34
    |
195 |             account.get_login(), account.get_active_session()
    |                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 2 errors (1 warning)
```

* Причина:
* Исправление:
```
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 121e2fe..4d33699 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -189,11 +189,10 @@ class AccountManager:
 
     def call_logout(self, account: Account) -> OperationResponse:
         assert self.server_auth_data is not None
-        if not account.get_active_session():
+        session = account.get_active_session()
+        if not session:
             return OperationResponse(code=OperationResponse.NOT_LOGGED)
-        response = self.server_auth_data.logout(
-            account.get_login(), account.get_active_session()
-        )
+        response = self.server_auth_data.logout(account.get_login(), session)
         match response.code:
             case (
                 OperationResponse.SUCCEED
```

* Влияние на функциональность:
* Результат:
```
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 1 error (1 warning)
```


### 

* До:
```
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src\ru\hse\client\ApiClient.py:2:8
  |
2 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 1 error (1 warning)
```

* Причина:
* Исправление:
```
diff --git a/requirements-dev.txt b/requirements-dev.txt                                                               
index 42daf2f..790f3c7 100644          
--- a/requirements-dev.txt
+++ b/requirements-dev.txt
@@ -3,4 +3,5 @@ black==26.12.0
 flake8==7.5.0
 pyrefly==1.5.3
 vulture==2.16
-flake8_cognitive_complexity==0.1.0
\ No newline at end of file
+flake8_cognitive_complexity==0.1.0
+types-requests==2.33.0.20261030
\ No newline at end of file
```

* Влияние на функциональность:
* Результат:
```
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 1 error
```

### 

* До:
```
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src\ru\hse\client\ApiClient.py:30:9
   |
30 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
 INFO 1 error
```

* Причина:
* Исправление:
```
diff --git a/src/ru/hse/client/ApiClient.py b/src/ru/hse/client/ApiClient.py
index a851339..bdc41c4 100644
--- a/src/ru/hse/client/ApiClient.py
+++ b/src/ru/hse/client/ApiClient.py
@@ -27,8 +27,8 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
-    def deposit(self, login, session, amount):
-        json_body = {"login": login, "session": session, "amount": amount}
+    def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
+        json_body = {"login": login, "session": session, "amount": balance}
         headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
```

* Влияние на функциональность:
* Результат:
```
 INFO 0 errors
```

### 

* До:
```
F......................................................................                                         [100%]
====================================================== FAILURES ======================================================
________________________________ TestServerClientSystem.test_client_register_success _________________________________

self = <TestServerClientSystem.TestServerClientSystem object at 0x00000269C68C0910>

    def test_client_register_success(self):
        # arrange
        rand_value = randint(0, 2000)
        login = f"loginRegisterCorrect_{rand_value}"
    
        # act
>       account = self.client.register(login, "somePassword")

tests\ru\hse\client\TestServerClientSystem.py:76: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.client.Client.Client object at 0x00000269C6E0C050>, login = 'loginRegisterCorrect_200'
password = 'somePassword'

    def register(self, login, password):
        size = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            exs = self.account_manager.get_exceptions()[size:]
            for oe in exs:
                if oe.response.code in [
                    OperationResponse.NULL_ARGUMENT,
                    OperationResponse.ALREADY_INITIATED,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.CONNECTION_ERROR,
                ]:
>                   raise oe
E                   ru.hse.OperationException.OperationException: UNDEFINED ERROR[404 Client Error: Not Found for url: http://localhost:7000/register]

src\ru\hse\client\Client.py:31: OperationException
============================================== short test summary info ===============================================
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success - ru.hse.OperationException.OperationException: UNDEFINED ERROR[404 Client Error: Not Found for url: http://localhos...
1 failed, 70 passed in 8.69s      
```

* Причина:
* Исправление:
```
diff --git a/tests/ru/hse/client/TestServerClientSystem.py b/tests/ru/hse/client/TestServerClientSystem.py
index 39bcfe2..116f6b5 100644
--- a/tests/ru/hse/client/TestServerClientSystem.py
+++ b/tests/ru/hse/client/TestServerClientSystem.py
@@ -1,23 +1,36 @@
 import os
 import time
-import socket
 import pytest
+import requests
 from subprocess import Popen, PIPE
 from pathlib import Path
 from random import randint
 
 from ru.hse.client.Client import Client
 
+SERVER_URL = "http://localhost:7000"
 
-def _wait_port(host: str, port: int, timeout_s: float = 10.0) -> None:
+
+def _wait_server_ready(base_url: str, timeout_s: float = 10.0) -> None:
+    """Wait until the server answers on its routes, not merely until the port opens.
+
+    The server starts listening before its routes are registered, so a request
+    sent right after the port opens may get 404. Any non-404 reply to the
+    probe request means the routes are in place.
+    """
+    probe = {"login": "__readiness_probe__", "password": "__probe__"}
     deadline = time.time() + timeout_s
     while time.time() < deadline:
         try:
-            with socket.create_connection((host, port), timeout=0.3):
+            response = requests.post(f"{base_url}/login", json=probe, timeout=0.5)
+            if response.status_code != 404:
                 return
-        except OSError:
-            time.sleep(0.1)
-    raise RuntimeError(f"Server did not start on {host}:{port} within {timeout_s}s")
+        except requests.RequestException:
+            pass
+        time.sleep(0.1)
+    raise RuntimeError(
+        f"Server routes were not ready at {base_url} within {timeout_s}s"
+    )
 
 
 class TestServerClientSystem:
@@ -41,7 +54,7 @@ class TestServerClientSystem:
             text=True,
         )
 
-        _wait_port("127.0.0.1", 7000, timeout_s=12)
+        _wait_server_ready(SERVER_URL, timeout_s=12)
 
         yield "local-server"
 
```

* Влияние на функциональность:
* Результат:
```
.......................................................................                   [100%]
71 passed in 8.30s
```


### Удаление недостижимого кода

* До:
```
vulture src
src\ru\hse\Account.py:16: unused attribute '_private_key' (60% confidence)
src\ru\hse\client\ApiClient.py:77: unused method 'ping_server' (60% confidence)
src\ru\hse\client\ApiClient.py:80: unused method 'ping' (60% confidence)
src\ru\hse\client\ApiClient.py:80: unused variable 'retry_count' (100% confidence)
src\ru\hse\client\Client.py:7: unused class 'Client' (60% confidence)
src\ru\hse\client\Client.py:16: unused method 'get_account_manager' (60% confidence)
src\ru\hse\IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src\ru\hse\IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src\ru\hse\OperationResponse.py:25: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:26: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:27: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:30: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:31: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:32: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:33: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:34: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src\ru\hse\OperationResponse.py:125: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:128: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:131: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:140: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:141: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:144: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:147: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src\ru\hse\OperationResponse.py:150: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

* Причина:
* Исправление:
```
diff --git a/run_checks.sh b/run_checks.sh
index 55332fb..7cc2168 100644
--- a/run_checks.sh
+++ b/run_checks.sh
@@ -21,7 +21,7 @@ run_step 01-black      black --check --diff src
 run_step 02-flake8     flake8 src --extend-ignore=CCR001
 run_step 03-cognitive  flake8 src --select=CCR001 --max-cognitive-complexity=7
 run_step 04-pyrefly    pyrefly check
-run_step 05-vulture    vulture src
+run_step 05-vulture    vulture src vulture_whitelist.py
 run_step 06-bandit     bandit -r src
 run_step 07-pytest     python -m pytest -q
 
diff --git a/src/ru/hse/Account.py b/src/ru/hse/Account.py
index 91605de..6f9dd4d 100644
--- a/src/ru/hse/Account.py
+++ b/src/ru/hse/Account.py
@@ -1,5 +1,3 @@
-import random
-
 from typing import Optional
 
 from ru.hse.IAccountDataSource import IAccountDataSource
@@ -12,11 +10,6 @@ class Account:
         self.login = login
         self.active_session = None
 
-        r = random.Random(hash(login))
-        self._private_key: list[str] = [
-            f"{r.getrandbits(64)} {r.random()}" for _ in range(256)
-        ]
-
     def get_login(self) -> str:
         return self.login
 
diff --git a/src/ru/hse/client/ApiClient.py b/src/ru/hse/client/ApiClient.py
index bdc41c4..efe6684 100644
--- a/src/ru/hse/client/ApiClient.py
+++ b/src/ru/hse/client/ApiClient.py
@@ -74,9 +74,6 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
-    def ping_server(self, host: str):
-        return subprocess.Popen(f"ping -1 {host}", shell=True)
-
     def ping(self, host: str, retry_count: int) -> bool:
         proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
         return proc.wait() == 0
diff --git a/vulture_whitelist.py b/vulture_whitelist.py
new file mode 100644
index 0000000..a1709a2
--- /dev/null
+++ b/vulture_whitelist.py
@@ -0,0 +1,19 @@
+"""Vulture whitelist: names that look unused but are required.
+
+Each entry is a false positive; the reason is given next to it.
+"""
+
+_.Client  # public entry point, imported by tests (vulture does not scan tests)
+_.get_account_manager  # public test hook of Client
+_.ping  # abstract method of IAuthorizationSource and its ApiClient implementation
+_.retry_count  # parameter fixed by the interface signature (pyrefly checks names)
+
+# Public response singletons of OperationResponse, assigned after class definition
+_.ACCOUNT_MANAGER_RESPONSE
+_.NO_USER_INCORRECT_PASSWORD_RESPONSE
+_.UNDEFINED_ERROR_RESPONSE
+_.SUCCEED_RESPONSE
+_.NO_MONEY_RESPONSE
+_.ENCODING_ERROR_RESPONSE
+_.ALREADY_INITIATED_RESPONSE
+_.NULL_ARGUMENT_EXCEPTION
\ No newline at end of file
```

* Влияние на функциональность:
* Результат:
```
$ vulture src vulture_whitelist.py
(вывод пуст: замечаний нет)
$ echo $?
0
```



### Дополнительный анализ `tests/` инструментом vulture

**Команда:** `vulture src tests`

**Результат:** 138 замечаний. Из них 21 относится к `src` и совпадает с обычным прогоном `vulture src` (это ложные срабатывания, которые перечислены в `vulture_whitelist.py`, см. раздел шага 5). Остальные 117 относятся к `tests/`. Из `src` пропали `Client` и `get_account_manager` не пропали: `Client` перестал считаться неиспользуемым, потому что тесты его импортируют (при запуске только по `src` vulture этого не видит), а `get_account_manager` по-прежнему не используется ни в `src`, ни в `tests` и остаётся в белом списке как публичный тестовый хук.

Замечания по `tests/` делятся на четыре группы.

| Группа | Кол-во | Вид | Оценка |
|---|---|---|---|
| Атрибуты `return_value` у моков | 78 | `unused attribute 'return_value'` | Ложное срабатывание |
| Атрибуты `side_effect` у моков | 5 | `unused attribute 'side_effect'` | Ложное срабатывание |
| Фикстура `server_for_tests` | 1 | `unused method` | Ложное срабатывание |
| Локальные переменные `encoded_password`, `encodedIncorrect`, `manager` | 32 (28 + 3 + 1) | `unused variable` | Реальный (незначительный) мёртвый код в тестах |
| Атрибут `activeSession` | 1 | `unused attribute` | Реальная ошибка в тесте |

#### 1. Ложные срабатывания на моках (`return_value`, `side_effect`, 83 замечания)
В тестах поведение моков задаётся присваиванием, например:
```python
self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
```
Vulture видит присваивание атрибуту, но не видит чтения этого атрибута, потому что читает его не код проекта, а сама библиотека `unittest.mock` при вызове мока (`auth_source.login(...)` вернёт заданное значение). Это штатный способ настройки моков, а не мёртвый код. Статический анализатор не может проследить такое косвенное использование, поэтому срабатывания ожидаемы и не требуют правок в тестах. Исправлять их через `# noqa` или белый список не нужно: задание требует различать такие случаи, а не скрывать их, и тесты в обязательную проверку vulture (`vulture src`) не входят.

#### 2. Ложное срабатывание на фикстуре (`server_for_tests`, 1 замечание)
Метод `TestServerClientSystem.server_for_tests` объявлен с `@pytest.fixture(scope="module", autouse=True)`. Его никто не вызывает явно: pytest находит его по декоратору и запускает автоматически (`autouse=True`) перед тестами модуля. Это динамический вызов через рефлексию, статический анализ его не видит. Ложное срабатывание.

#### 3. Реальный мёртвый код в тестах (`encoded_password`, `encodedIncorrect`, `manager`, 32 замечания)
В ряде тестов вычисляется значение, которое затем нигде не читается, например:
```python
encoded_password = AccountManager.get_encoded_password(correct_password)
```
Переменная присваивается на этапе подготовки (arrange), но дальше в тесте не используется, так как нужные значения передаются в моки напрямую. Это остатки подготовительного кода, на результат тестов они не влияют, поэтому это настоящий (хотя и безвредный) мёртвый код, а не ложное срабатывание. Аналогично переменная `manager` в `TestServerlessAccountManagerAuth.py` (тест `test_login_null_argument_second`) создаётся и не используется. Решение: тесты не менялись, поскольку это исходные тесты задания и их изменение выходит за рамки требований (задание требует исправлять код проекта, а в тестах только разделить настоящий и ложный мёртвый код). Удаление этих строк безопасно, и при желании их можно убрать отдельным коммитом.

#### 4. Реальная ошибка в тесте (`activeSession`, 1 замечание)
В `TestServerlessClientIntegrationAuth.py` выполняется присваивание `a.activeSession = session_id`, тогда как в классе `Account` атрибут называется `active_session`. Это опечатка в стиле camelCase (унаследована от Java-версии): присваивание создаёт новый, никем не используемый атрибут и не влияет на поведение аккаунта. Vulture указал на настоящий дефект теста, а не на ложное срабатывание. Тест при этом проходит, так как в нём сессия, судя по всему, задаётся другим способом (моками). Правка (`a.active_session = session_id`) не нужна для прохождения тестов, поэтому оставлена как замечание.

#### Вывод
- Из 117 замечаний в `tests/` 84 ложные (83 на моках, 1 на фикстуре) и 33 относятся к реальному мёртвому коду или ошибкам в тестах.
- В CI vulture запускается только по `src` с белым списком: `vulture src vulture_whitelist.py`. Анализ `tests/` выполнен отдельно и приложен к отчёту (`report\extra\vulture-tests.txt`), чтобы не засорять обязательную проверку шумом от моков.
---


### 

* До:
```

```

* Причина:
* Исправление:
```

```

* Влияние на функциональность:
* Результат:
```

```