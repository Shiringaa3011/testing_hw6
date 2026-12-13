# Аналитический отчёт

## Структура отчёта

```
report/before      # ручной прогон анализаторов до исправлений
report/before-ci   # вывод CI до исправлений (artifact первого красного запуска)
report/after       # ручной прогон анализаторов после исправлений
report/after-ci    # вывод CI после исправлений
report/GitHubURL.txt # ссылка на репозиторий
report/report.md   # аналитический отчёт (вы находитесь здесь)
report/extra       # дополнительный анализ tests/: vulture-tests.txt, bandit-tests.txt
```

## Исправления

### 0. Форматирование (black)

* До: `report\before-ci\01-black.txt`
* Причина: код не соответствовал стилю black (длина строк, кавычки, пустые строки, переносы). Один файл (`AccountManager.py`) black не мог обработать вообще из-за `IndentationError`, поэтому шаг был выполнен после п. 1.
* Исправление: выполнена команда `black src tests`; изменения только форматирующие.
* Влияние на функциональность: нет. black меняет только оформление; после запуска число пройденных тестов не изменилось (71 passed).
* Результат:
```
$ black --check --diff src
All done! ✨ 🍰 ✨
```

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

* До: для пунктов 3-6 вывод терминала до исправлений находится в `report\before-ci\02-flake8.txt`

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

### 4. Отсутствие необходимых импортов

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


### 5. Дублирующий импорт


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


### 6. F821 undefined name 'timeout' (`ApiClient.py`, метод `withdraw`)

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

* До: для пунктов 7-8 вывод терминала до исправлений находится в `report\before-ci\03-cognitive.txt`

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


### 8. Когнитивная сложность `OperationResponse.py`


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

### 9. Тип возвращаемого значения `get_exceptions` (`bad-index`, 3 ошибки)

* До: для пунктов 9-17 вывод терминала до исправлений находится в `report\before-ci\04-pyrefly.txt`

* Причина: метод `get_exceptions` был аннотирован как `Collection[OperationException]`, а `Client` берёт от результата срез `[size:]`. У абстрактного `Collection` нет индексации, поэтому анализатор считает срез недопустимым, хотя фактически метод возвращает `list`.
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

* Влияние на функциональность: нет. Меняется только аннотация, а возвращаемое значение уже было списком (`list(self.exceptions_list)`). Импорт `Collection` стал не нужен и удалён.



### 10. Неверные вызовы конструктора `OperationException` (`bad-argument-count`, `missing-argument`, `unexpected-keyword`, 4 ошибки)

* Причина: конструктор `OperationException.__init__(self, resp)` принимает один аргумент, ответ `OperationResponse`. Три места передавали ему код и тело отдельными аргументами (`OperationException(code, response)`, `OperationException(code=..., body=...)`), как будто это сам `OperationResponse`. Это реальный дефект: ветка `case _` при выполнении падала бы с `TypeError`.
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

* Влияние на функциональность: исправлено поведение в редкой ветке «получен неизвестный код ответа». Раньше она приводила к исключению `TypeError`, теперь в список исключений менеджера добавляется `OperationException` с ответом `INCORRECT_RESPONSE`, как это делает остальной код (например, `Account`). Для обычных сценариев поведение не меняется. Строки в diff длиннее 88 символов, после `black` они будут перенесены; обновите diff после форматирования.




### 11. Сужение `str | None` для пароля (`bad-argument-type`, 2 ошибки)


* Причина: `get_encoded_password` возвращает `Optional[str]` (`None` при пустом пароле), а `call_register` и `call_login` принимают `str`. Анализатор не может доказать, что результат не `None`, хотя пустой пароль отсекается проверкой выше.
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

* Влияние на функциональность: нет. Сигнатуру `get_encoded_password` менять нельзя, её напрямую вызывают тесты. Добавлена явная проверка `hashed is None`, как рекомендует сам pyrefly. На практике ветка недостижима, потому что пустые логин и пароль возвращаются раньше (`NULL_ARGUMENT`), поэтому наблюдаемое поведение не меняется; ветка лишь делает контракт типа явным.



### 12. Присваивание элементов списка `[None] * 256` (`unsupported-operation`)

* Причина: список создавался как `[None] * 256`, и анализатор выводил для него тип `list[None]`, после чего запись строк в элементы считалась ошибкой типа.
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

* Влияние на функциональность: нет. Список строится сразу из значений в том же порядке и из того же генератора `random.Random(hash(login))`, поэтому значения совпадают с прежними. Позже этот атрибут удалён как мёртвый код (см. пункт 19).


### 13. Вызов строки в `OperationResponse.__str__` (`not-callable`)


* Причина: `sb` это строка, а код пытался её вызвать (`return sb()`). Это реальный дефект: `str(response)` падал с `TypeError`, если у ответа есть тело, а возврат стоял внутри `if` и поэтому для ответа без тела метод отрабатывал нормально.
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

* Влияние на функциональность: исправлено падение `__str__` для ответов с телом. Теперь метод всегда возвращает строку вида `КОД[тело]` или просто `КОД`. `f"[{self.body}]"` даёт тот же результат, что `f"[{str(self.body)}]"`.


### 14. Метод `helper_function` без `self` (`bad-function-definition`)

* Причина: в классе объявлен метод без параметра `self` и не помеченный `@staticmethod`. Кроме того, после `return` стоит недостижимый `print`, а сам метод нигде не вызывается в `src` и `tests` (то же замечание дал vulture).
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

* Влияние на функциональность: нет. Метод никогда не вызывался и не мог быть вызван на экземпляре без ошибки.


### 15. `Optional[int]` сессии в `call_logout` (`bad-argument-type`)

* Причина: метод дважды вызывал `account.get_active_session()`. Проверка `if not ...` относилась к первому вызову, а в `logout` передавался результат второго, для которого анализатор не знает, что он не пустой. Тип у `active_session` при этом выводился как `Unknown | None`.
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

* Влияние на функциональность: нет. Условие осталось `if not session`, поэтому для пустой сессии (включая `0`) по-прежнему возвращается `NOT_LOGGED`; значение читается один раз, а не дважды.
* Примечание: позднее (п. 28) условие `if not session` заменено на `if session is None`, потому что сервер может выдать допустимую сессию `0`.


### 16. Заглушки типов для `requests` (`untyped-import`, предупреждение)

* Причина: у библиотеки `requests` нет собственных аннотаций типов, они поставляются отдельным пакетом `types-requests`, который не был установлен.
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

* Влияние на функциональность: нет. Пакет содержит только описания типов, нужен лишь анализатору и в `requirements-dev.txt`, в рабочий код проекта не попадает. Версия закреплена для воспроизводимости результатов в CI. `pyrefly.toml` не менялся.

### 17. Имя параметра `amount` в `ApiClient.deposit` (`bad-override-param-name`)

* Причина: в интерфейсе `IAccountDataSource` третий параметр называется `balance`, а реализация называла его `amount`. Вызов по имени через интерфейс сломался бы.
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

* Влияние на функциональность: нет. Параметр переименован и добавлены аннотации, ключ `"amount"` в JSON-запросе к серверу сохранён (это формат протокола). Вызовы в проекте и тестах позиционные, поэтому переименование безопасно.
* Результат:
```
 INFO 0 errors
```

### 18. Нестабильный тест `test_client_register_success`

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

* Причина: сервер из `HomeTask04Java.jar` открывает порт 7000 раньше, чем регистрирует маршруты. Тест ждал только открытия порта (`_wait_port`) и сразу отправлял запрос на `/register`, получая 404. Гонка воспроизведена отдельно: в 2 из 6 запусков сервера первый запрос после открытия порта возвращал 404. Падал первый по порядку тест, остальные проходили, поэтому результат был плавающим.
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

* Влияние на функциональность: меняется только тест, код проекта не затронут. Ожидание готовности теперь проверяет ответ маршрута (пробный запрос на `/login` с несуществующим пользователем, который ничего не создаёт на сервере), а не открытие порта.
* Результат:
```
.......................................................................                   [100%]
71 passed in 8.30s
```


### 19. Мёртвый код и белый список vulture

* До: находится в файле `report\before-ci\05-vulture.txt`
* Причина: vulture нашёл реальный мёртвый код и ряд ложных срабатываний. Реальные: приватный атрибут `Account._private_key` (вычислялся при создании каждого аккаунта и нигде не читался в `src` и `tests`) вместе с `import random`, и метод `ApiClient.ping_server` (нигде не вызывался, содержал ошибку `ping -1` и `shell=True`). Остальные замечания ложные: публичная точка входа `Client`, тестовый хук `get_account_manager`, абстрактный метод `ping` и параметр `retry_count`, зафиксированные интерфейсом, а также публичные константы-синглтоны `*_RESPONSE` класса `OperationResponse`. Их причины записаны в `vulture_whitelist.py`.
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
diff --git a/.github/workflows/static-analysis.yml b/.github/workflows/static-analysis.yml
index 4b7c31d..cdd25e6 100644
--- a/.github/workflows/static-analysis.yml
+++ b/.github/workflows/static-analysis.yml
@@ -52,7 +52,7 @@ jobs:
       - name: 5. vulture
         id: vulture
         if: always()
-        run: vulture src 2>&1 | tee report/05-vulture.txt
+        run: vulture src vulture_whitelist.py 2>&1 | tee report/05-vulture.txt
 
       - name: 6. bandit
         id: bandit
```

* Влияние на функциональность: нет. Удалённые элементы нигде не используются; белый список на выполнение программы не влияет. Команда шага vulture в `run_checks.sh` и в `.github/workflows/static-analysis.yml` изменена на `vulture src vulture_whitelist.py`.
* Результат:
```
$ vulture src vulture_whitelist.py
(вывод пуст: замечаний нет)
$ echo $?
0
```



### 20. bandit B501: отключена проверка сертификата (`verify=False`)

* До: для пунктов 20-25 вывод терминала до исправлений находится в `report\before-ci\06-bandit.txt`

* Причина: вызов `requests.post(..., verify=False)` в `ApiClient.deposit` отключает проверку TLS-сертификата сервера, что допускает перехват трафика (MITM). Уровень High. Параметр оставлен в одном из шести запросов и не нужен: сервер доступен по `http://localhost`, где TLS не используется.

* Исправление:
```
diff --git a/src/ru/hse/client/ApiClient.py b/src/ru/hse/client/ApiClient.py
index efe6684..5565ff2 100644
--- a/src/ru/hse/client/ApiClient.py
+++ b/src/ru/hse/client/ApiClient.py
@@ -35,7 +35,6 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
                 f"{self.connection_uri}/account/deposit",
                 json=json_body,
                 headers=headers,
-                verify=False,
             )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
```

* Влияние на функциональность: нет. По протоколу `http` параметр ни на что не влиял; при переходе на `https` проверка сертификата теперь работает как у остальных запросов клиента.

### 21. bandit B113: запросы без таймаута (6 мест)

* Причина: `requests.post` без параметра `timeout` может ждать ответа бесконечно, поэтому зависший сервер заблокирует клиент (риск отказа в обслуживании, CWE-400). Замечания по методам `withdraw`, `deposit`, `get_balance`, `register`, `login`, `logout` класса `ApiClient`. Уровень Medium.
* Исправление:
```
diff --git a/src/ru/hse/client/ApiClient.py b/src/ru/hse/client/ApiClient.py
index 5565ff2..b3e982f 100644
--- a/src/ru/hse/client/ApiClient.py
+++ b/src/ru/hse/client/ApiClient.py
@@ -5,6 +5,7 @@ from ru.hse.IAccountDataSource import IAccountDataSource
 from ru.hse.IAuthorizationSource import IAuthorizationSource
 from ru.hse.OperationResponse import OperationResponse
 
+REQUEST_TIMEOUT_S = 10.0
 
 class ApiClient(IAccountDataSource, IAuthorizationSource):
     def __init__(self, url):
@@ -19,6 +20,7 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
                 f"{self.connection_uri}/account/withdraw",
                 json=json_body,
                 headers=headers,
+                timeout=REQUEST_TIMEOUT_S
             )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
@@ -35,6 +37,7 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
                 f"{self.connection_uri}/account/deposit",
                 json=json_body,
                 headers=headers,
+                timeout=REQUEST_TIMEOUT_S
             )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
@@ -51,6 +54,7 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
                 f"{self.connection_uri}/account/balance",
                 json=json_body,
                 headers=headers,
+                timeout=REQUEST_TIMEOUT_S
             )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
@@ -64,7 +68,7 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
         headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
-                f"{self.connection_uri}/register", json=data, headers=headers
+                f"{self.connection_uri}/register", json=data, headers=headers, timeout=REQUEST_T
IMEOUT_S
             )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
@@ -83,7 +87,7 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
 
         try:
             response = requests.post(
-                f"{self.connection_uri}/login", json=data, headers=headers
+                f"{self.connection_uri}/login", json=data, headers=headers, timeout=REQUEST_TIME
OUT_S
             )
 
             response.raise_for_status()
@@ -98,7 +102,7 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
         headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
-                f"{self.connection_uri}/account/logout", json=json_body, headers=headers
+                f"{self.connection_uri}/account/logout", json=json_body, headers=headers, timeou
t=REQUEST_TIMEOUT_S
             )
 
             response.raise_for_status()
```

* Влияние на функциональность: если сервер не отвечает дольше 10 секунд, запрос прерывается исключением `requests.Timeout`. Оно перехватывается существующим `except Exception` и превращается в `UNDEFINED_ERROR`, как и остальные сбои. При нормальной работе поведение не меняется: сервер отвечает за доли секунды.


### 22. bandit B602: `shell=True` в `ApiClient.ping` и сопутствующие B603, B404

* Причина: команда `ping` формировалась строкой с подстановкой `host` и запускалась через `shell=True`, то есть произвольное значение `host` могло внедрить команды оболочки (CWE-78). Уровень High. После перехода на список аргументов bandit выдаёт ещё два сопутствующих замечания Low: `B603` (вызов subprocess без shell) и `B404` (импорт subprocess).
* Исправление:
```
diff --git a/src/ru/hse/client/ApiClient.py b/src/ru/hse/client/ApiClient.py
index b3e982f..08986cd 100644
--- a/src/ru/hse/client/ApiClient.py
+++ b/src/ru/hse/client/ApiClient.py
@@ -1,5 +1,7 @@
-import subprocess
 import requests
+import ipaddress
+import shutil
+import subprocess  # nosec B404 - used only by ping(): fixed argument list, no shell
 
 from ru.hse.IAccountDataSource import IAccountDataSource
 from ru.hse.IAuthorizationSource import IAuthorizationSource
@@ -78,8 +80,16 @@ class ApiClient(IAccountDataSource, IAuthorizationSource):
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def ping(self, host: str, retry_count: int) -> bool:
-        proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
-        return proc.wait() == 0
+        ping_exe = shutil.which("ping")
+        if ping_exe is None:
+            return False
+        try:
+            address = str(ipaddress.ip_address(host))
+        except ValueError:
+            return False
+        # Fixed argument list, no shell; host is validated as an IP address above.
+        proc = subprocess.run([ping_exe, "-c", "1", address], check=False)  # nosec B603
+        return proc.returncode == 0
 
     def login(self, login: str, password: str) -> OperationResponse:
         data = {"login": login, "password": password}
```

* Влияние на функциональность: метод `ping` теперь принимает только IP-адреса, а не имена хостов (иначе пришлось бы пропускать произвольные строки в команду). Метод не используется внутри проекта и тестами, он реализует абстрактный метод интерфейса. Подавления `B603` и `B404` обоснованы в таблице исключений ниже.


### 23. bandit B101: `assert` в `AccountManager` (3 места)

* Причина: `assert self.server_auth_data is not None` в методах `call_register`, `call_login`, `call_logout` используется как проверка логики. При запуске Python с флагом `-O` такие проверки удаляются, и код дальше работал бы без защиты. Уровень Low.
* Исправление:
```
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 5b8ab43..8a6719f 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -143,7 +143,9 @@ class AccountManager:
             return None
 
     def call_register(self, login: str, password: str) -> OperationResponse:
-        assert self.server_auth_data is not None
+        auth_source = self.server_auth_data
+        if auth_source is None:
+            return OperationResponse(code=OperationResponse.UNDEFINED_ERROR)
         response = self.server_auth_data.register(login, password)
         if response.code == OperationResponse.SUCCEED:
             answer = response.body
@@ -169,7 +171,9 @@ class AccountManager:
         )
 
     def call_login(self, login: str, password: str) -> OperationResponse:
-        assert self.server_auth_data is not None
+        auth_source = self.server_auth_data
+        if auth_source is None:
+            return OperationResponse(code=OperationResponse.UNDEFINED_ERROR)
         response = self.server_auth_data.login(login, password)
         if response.code == OperationResponse.SUCCEED:
             answer = response.body
@@ -196,7 +200,9 @@ class AccountManager:
         )
 
     def call_logout(self, account: Account) -> OperationResponse:
-        assert self.server_auth_data is not None
+        auth_source = self.server_auth_data
+        if auth_source is None:
+            return OperationResponse(code=OperationResponse.UNDEFINED_ERROR)
         session = account.get_active_session()
         if not session:
             return OperationResponse(code=OperationResponse.NOT_LOGGED)
```

* Влияние на функциональность: в штатной работе поведение то же, поскольку источник авторизации задаётся при создании менеджера. Для невозможного на практике состояния (источник не задан) вместо `AssertionError` возвращается ответ `UNDEFINED_ERROR`, как это принято в остальном коде. Типизатор по-прежнему видит сужение до `IAuthorizationSource`.


### 24. bandit B107: «пароль по умолчанию» в `get_encoded_password`


* Причина: bandit реагирует на значение по умолчанию `password: str = ""` у параметра с именем `password`. Пустая строка здесь означает «пароль не задан», а не зашитый пароль, то есть срабатывание ложное по смыслу, но его можно убрать без `nosec`. Уровень Low.
* Исправление:
```
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 8a6719f..6366409 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -21,7 +21,7 @@ class AccountManager:
         self.init(serv, server_accounts_data)
 
     @staticmethod
-    def get_encoded_password(password: str = "") -> Optional[str]:
+    def get_encoded_password(password: str) -> Optional[str]:
         return f"encoded_{password}" if password else None
 
     def init(self, auth_source: IAuthorizationSource, data_source: IAccountDataSource):
```

* Влияние на функциональность: нет. Все вызовы в проекте и тестах передают пароль явно; для пустой строки метод по-прежнему возвращает `None`. Единственное отличие: вызов совсем без аргумента теперь невозможен.


### 25. bandit B403: импорт `pickle` в `OperationResponse`

* Причина: bandit предупреждает об импорте `pickle` как о потенциальном источнике уязвимости десериализации недоверенных данных (CWE-502). Уровень Low.
* Исправление:
```
diff --git a/src/ru/hse/OperationResponse.py b/src/ru/hse/OperationResponse.py
index 16f266f..e0238da 100644
--- a/src/ru/hse/OperationResponse.py
+++ b/src/ru/hse/OperationResponse.py
@@ -1,5 +1,5 @@
 import base64
-import pickle
+import pickle # nosec B403 - dumps() of own objects only, no loads()
 from typing import Any
 
 from javaobj import load
```

* Влияние на функциональность: нет, меняется только комментарий. Это документированное исключение, перечисленное в таблице ниже.

* Результат:
```
[main]  INFO    profile include tests: None
[main]  INFO    profile exclude tests: None
[main]  INFO    cli include tests: None
[main]  INFO    cli exclude tests: None
[main]  INFO    running on Python 3.14.0
[manager]       WARNING Test in comment: dumps is not a test name or id, ignoring
[manager]       WARNING Test in comment: of is not a test name or id, ignoring
[manager]       WARNING Test in comment: own is not a test name or id, ignoring
[manager]       WARNING Test in comment: objects is not a test name or id, ignoring
[manager]       WARNING Test in comment: only is not a test name or id, ignoring
[manager]       WARNING Test in comment: no is not a test name or id, ignoring
[manager]       WARNING Test in comment: loads is not a test name or id, ignoring
[manager]       WARNING Test in comment: used is not a test name or id, ignoring
[manager]       WARNING Test in comment: only is not a test name or id, ignoring
[manager]       WARNING Test in comment: by is not a test name or id, ignoring
[manager]       WARNING Test in comment: ping is not a test name or id, ignoring
[manager]       WARNING Test in comment: fixed is not a test name or id, ignoring
[manager]       WARNING Test in comment: argument is not a test name or id, ignoring
[manager]       WARNING Test in comment: list is not a test name or id, ignoring
[manager]       WARNING Test in comment: no is not a test name or id, ignoring
[manager]       WARNING Test in comment: shell is not a test name or id, ignoring
Run started:2026-12-13 18:27:22.203886+00:00

Test results:
        No issues identified.

Code scanned:
        Total lines of code: 692
        Total lines skipped (#nosec): 0

Run metrics:
        Total issues (by severity):
                Undefined: 0
                Low: 0
                Medium: 0
                High: 0
        Total issues (by confidence):
                Undefined: 0
                Low: 0
                Medium: 0
                High: 0
Files skipped (0):
```

* Комментарий к результату: строки `WARNING Test in comment: ... is not a test name or id` выдаёт разбор комментариев `# nosec` в bandit: он принимает слова пояснения после кода (`B403`, `B404`) за идентификаторы тестов и игнорирует их. Подавления при этом работают (в сводке bandit `Total potential issues skipped due to specifically being disabled: 3`), замечаний нет, код возврата 0. Предупреждения касаются только оформления комментариев и на результат проверки не влияют.

### 26. Исправление исправлений (`pyrefly`)

* До:
```
ERROR Object of class `NoneType` has no attribute `register` [missing-attribute]
   --> src\ru\hse\client\AccountManager.py:149:20
    |
149 |         response = self.server_auth_data.register(login, password)
    |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ERROR Object of class `NoneType` has no attribute `login` [missing-attribute]
   --> src\ru\hse\client\AccountManager.py:177:20
    |
177 |         response = self.server_auth_data.login(login, password)
    |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
ERROR Object of class `NoneType` has no attribute `logout` [missing-attribute]
   --> src\ru\hse\client\AccountManager.py:209:20
    |
209 |         response = self.server_auth_data.logout(account.get_login(), session)
    |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
 INFO 3 errors
```

* Причина: в п. 23 проверка `if auth_source is None` была добавлена, но дальше вызовы остались через `self.server_auth_data`. Проверка сужает тип только локальной переменной, а не атрибута, поэтому после удаления `assert` pyrefly снова считал атрибут возможным `None`.
* Исправления:
```
diff --git a/src/ru/hse/client/AccountManager.py b/src/ru/hse/client/AccountManager.py
index 6366409..440bb01 100644
--- a/src/ru/hse/client/AccountManager.py
+++ b/src/ru/hse/client/AccountManager.py
@@ -146,7 +146,7 @@ class AccountManager:
         auth_source = self.server_auth_data
         if auth_source is None:
             return OperationResponse(code=OperationResponse.UNDEFINED_ERROR)
-        response = self.server_auth_data.register(login, password)
+        response = auth_source.register(login, password)
         if response.code == OperationResponse.SUCCEED:
             answer = response.body
             if answer and isinstance(answer, int):  # Assuming int instead of Long
@@ -174,7 +174,7 @@ class AccountManager:
         auth_source = self.server_auth_data
         if auth_source is None:
             return OperationResponse(code=OperationResponse.UNDEFINED_ERROR)
-        response = self.server_auth_data.login(login, password)
+        response = auth_source.login(login, password)
         if response.code == OperationResponse.SUCCEED:
             answer = response.body
             if isinstance(answer, int):
@@ -206,7 +206,7 @@ class AccountManager:
         session = account.get_active_session()
         if not session:
             return OperationResponse(code=OperationResponse.NOT_LOGGED)
-        response = self.server_auth_data.logout(account.get_login(), session)
+        response = auth_source.logout(account.get_login(), session)
         match response.code:
             case (
                 OperationResponse.SUCCEED
```

* Влияние на функциональность: нет. Вызываются те же методы источника авторизации, но через уже проверенную локальную переменную.
* Результат:
```
INFO 0 errors
```


### 27. Исправление CI: ложный зелёный запуск

* До: первый запуск workflow завершился зелёным, хотя анализаторы на тот момент находили ошибки (`report\before` показывает ненулевые коды у всех 7 шагов).
* Причина: шаги выполняли `анализатор 2>&1 | tee файл`. По умолчанию GitHub запускает `run` под `bash -e` без `pipefail`, поэтому код возврата конвейера определялся командой `tee` (всегда 0), и упавший анализатор не краснил шаг. Фактически это были «зелёные заглушки», запрещённые заданием.
* Исправление: в job добавлено `defaults: run: shell: bash` (явный `bash` запускается с `-eo pipefail`). Дополнительно обновлены версии экшенов (предупреждения о Node.js 20 и устаревшем `setup-java@v4`). Шаги по-прежнему выполняются независимо (`if: always()`), чтобы отчёт содержал результат каждого анализатора, но упавший шаг красит весь запуск.
* Влияние на функциональность: нет, меняется только workflow.
* Результат: повторный запуск стал красным с теми же ошибками, что и локально (`report\before-ci`); итоговый запуск после исправлений зелёный (`report\after`).


### 28. Падение теста в CI при успешном локальном запуске: сессия `0`

* До:
```
>       assert account is not None
E       assert None is not None

tests/ru/hse/client/TestServerClientSystem.py:92: AssertionError
----------------------------- Captured stdout call -----------------------------
INCORRECT RESPONCE[SUCCEED[0]]
1 failed, 70 passed in 8.72s
```

* Причина: сервер `HomeTask04Java.jar` хранит состояние в файлах встроенной базы HSQLDB (`accounts.log`, `accounts.script`, `accounts.properties`) в папке `server/`. На «чистом» сервере, то есть в CI после свежего `checkout`, первый зарегистрированный пользователь получает сессию `0` (проверено запуском сервера в пустой папке). Локально в `server/` оставались файлы от прошлых запусков, счётчик уже был больше нуля, и дефект не проявлялся. Клиент и тест считали `0` отсутствием значения: `call_register` проверял `if answer and isinstance(answer, int)`, `call_logout` проверял `if not session`, а тест `assert account.active_session` не проходит для `0`. Ответ `SUCCEED` с телом `0` поэтому превращался в `INCORRECT_RESPONSE`.
* Исправление (фрагменты diff):
```
--- a/src/ru/hse/client/AccountManager.py   (call_register)
-            if answer and isinstance(answer, int):  # Assuming int instead of Long
+            if isinstance(answer, int):  # Assuming int instead of Long

--- a/src/ru/hse/client/AccountManager.py   (call_logout)
-        if not session:
+        if session is None:

--- a/tests/ru/hse/client/TestServerClientSystem.py   (обе проверки сессии)
-        assert account.active_session
+        assert account.active_session is not None

--- a/.gitignore
+server/*.lck
+server/*.log
+server/*.script
+server/*.properties
+server/*.tmp
+server/*.data
+server/*.backup
```
* Влияние на функциональность: исправлено поведение клиента для сессии `0`: регистрация теперь принимает такую сессию (как уже делал `call_login`), а выход (`logout`) не считает её отсутствующей. Для остальных значений сессии поведение не меняется. Файлы состояния сервера добавлены в `.gitignore`, чтобы они не попадали в репозиторий и не скрывали проблему при локальных запусках.
* Результат (чистая папка `server/`, затем повторный запуск с уже созданными файлами состояния):
```
.......................................................................  [100%]
71 passed
```

### Таблица исключений (`nosec`), для раздела «Правила работы с ошибками»

| Код | Место | Обоснование |
|---|---|---|
| B403 | `OperationResponse.py`, `import pickle` | Только `pickle.dumps` для собственных данных; `pickle.loads` для внешних данных не вызывается, ответы читает `javaobj`. |
| B404 | `ApiClient.py`, `import subprocess` | Модуль нужен только методу `ping`, который запускает команду без shell, с фиксированным списком аргументов. |
| B603 | `ApiClient.ping`, вызов `subprocess.run` | Аргументы фиксированы, адрес проверен через `ipaddress`, путь к программе получен через `shutil.which`. |

Исключения на уровне конфигурации (не `nosec`):

| Инструмент | Исключение | Где | Обоснование |
|---|---|---|---|
| flake8 | `max-line-length = 88` | `.flake8` | Лимит black по умолчанию; правило `E501` остаётся включённым, меняется только порог (п. 2). |
| flake8 | `ignore = E203, W503` | `.flake8` | Известные конфликты pycodestyle с форматированием black (срезы и перенос строки перед оператором). Отключены только эти два кода (п. 2). |
| vulture | 12 имён в белом списке | `vulture_whitelist.py` | Публичное API и интерфейсные имена: `Client`, `get_account_manager`, `ping`, `retry_count`, 8 констант `*_RESPONSE` (п. 19). У каждого имени в файле указана причина. |
| pyrefly | исключений нет | `pyrefly.toml` | Конфигурация из архива не менялась, директивы `# type: ignore` не использовались. |
| tests | исходники тестов не подавлялись | `tests/` | В тестах нет `# noqa` и `# nosec`; срабатывания анализаторов на тестах разобраны в разделах ниже. |



### Дополнительный анализ `tests/` инструментом vulture

**Команда:** `vulture src tests`

**Результат:** 138 замечаний. Из них 21 относится к `src` и совпадает с обычным прогоном `vulture src` (это ложные срабатывания, которые перечислены в `vulture_whitelist.py`, п. 19). Остальные 117 относятся к `tests/`. Отличия от прогона только по `src`: `Client` при совместном анализе больше не считается неиспользуемым, потому что его импортируют тесты (при запуске только по `src` vulture этого не видит), а `get_account_manager` по-прежнему не используется ни в `src`, ни в `tests` и остаётся в белом списке как публичный тестовый хук.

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

### Дополнительный анализ `tests/` инструментом bandit

**Команда:** `bandit -r tests` (полный вывод: `report/extra/bandit-tests.txt`)

**Результат:** 183 замечания, все уровня Low (Medium: 0, High: 0). По уверенности: 149 High и 34 Medium. Просканировано 1363 строки кода, подавлений `# nosec` в тестах нет. Это справочный анализ: обязательная проверка CI запускает bandit только по `src` и проходит с кодом 0. Исходные тесты не изменялись, замечания в них не подавлялись, а разобраны ниже.

| Код | Описание | Кол-во | Где | Оценка |
|---|---|---|---|---|
| B101 | `assert_used` | 142 | все 5 тестовых модулей (4 / 61 / 37 / 17 / 23) | Ложное срабатывание |
| B105 | `hardcoded_password_string` | 34 | 4 модуля (1 / 8 / 9 / 16) | Ложное срабатывание |
| B311 | `blacklist` (`random`) | 2 | `TestServerClientSystem.py:85, 99` | Ложное срабатывание |
| B110 | `try_except_pass` | 2 | `TestServerClientSystem.py:65, 77` | Осознанное решение в тестовой фикстуре |
| B404 | `blacklist` (`subprocess`) | 1 | `TestServerClientSystem.py:5` | Ложное срабатывание |
| B603 | `subprocess_without_shell_equals_true` | 1 | `TestServerClientSystem.py:48` | Ложное срабатывание |
| B607 | `start_process_with_partial_path` | 1 | `TestServerClientSystem.py:48` | Ложное срабатывание |
| | **Итого** | **183** | | |

#### B101: `assert` (142 замечания)
`assert` является основным механизмом проверок в pytest: pytest перехватывает его и показывает подробный отчёт о расхождении. Риск, который описывает bandit («при запуске Python с флагом `-O` assert удаляются»), в тестах не возникает: тесты запускаются командой `pytest` без `-O`, а удаление проверок, наоборот, лишило бы тест смысла и не создаёт уязвимости. Это самая массовая группа (78 % замечаний). В `src` эта проблема была настоящей (`assert` защищал логику программы, п. 23), поэтому там она исправлена кодом, а в тестах нет.

#### B105: «жёстко заданный пароль» (34 замечания, уверенность Medium)
Все срабатывания относятся к строковым константам в тестах: `'somePassword'` (32), `'wrongPassword'` (1) и `'__probe__'` (1, пробный запрос проверки готовности сервера). Это учебные значения, которые тест передаёт в локально запускаемый тестовый сервер или в мок; реальных учётных данных в проекте нет. bandit срабатывает по эвристике (имя `password` рядом со строковым литералом), поэтому уверенность Medium, а не High. Ложное срабатывание.

#### B311: генератор `random` (2 замечания)
В `TestServerClientSystem.py` вызов `randint` используется только для создания различающихся логинов (`loginRegisterCorrect_{число}`). Криптографическая стойкость не нужна, секретов он не формирует. Ложное срабатывание. В `src` аналогичное замечание исчезло после удаления неиспользуемого `Account._private_key` (п. 19).

#### B110: `try/except/pass` (2 замечания)
Обе конструкции находятся в блоке остановки сервера после тестов в фикстуре `server_for_tests`: ошибки записи команды `stop` и завершения процесса сознательно игнорируются, чтобы сбой при уборке не маскировал результат самих тестов. Это допустимое решение для тестовой инфраструктуры; в рабочем коде `src` аналогичных конструкций нет. Если бы тесты чинились, правильнее логировать исключение, но менять исходный тест выходит за рамки задания.

#### B404, B603, B607: запуск `java -jar` (3 замечания)
Фикстура запускает серверный `HomeTask04Java.jar` через `Popen(["java", "-jar", ...])`. Команда и аргументы заданы литералами в коде теста, внешний ввод в них не попадает, оболочка (`shell=True`) не используется, поэтому внедрение команды невозможно. `B607` указывает, что путь `java` не полный: это сознательно, чтобы использовать установленную в системе (или в CI) Java. Все три замечания ложные. В `src` аналогичные замечания (`B602`, `B603`, `B404`) устранены или подавлены точечно, потому что там команда зависела от переданного аргумента `host` (п. 22).

#### Вывод
- Все 183 замечания относятся к уровню Low. Реальных уязвимостей в тестах не обнаружено: 181 замечание ложные срабатывания, вызванные природой тестового кода (`assert`, учебные пароли, `random` для логинов, запуск фиксированной команды), и 2 замечания `B110` соответствуют осознанному поведению фикстуры.
- Подавления `# nosec` в тестах не использовались, исходники тестов не менялись (за исключением исправлений, описанных в п. 18 и п. 28, которые связаны с корректностью, а не с bandit).
- В CI bandit проверяет `src` без фильтрации по уровню и завершается с кодом 0 (`bandit -r src`).

---