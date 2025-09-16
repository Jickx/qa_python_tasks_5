from selenium import webdriver

driver = webdriver.Chrome()
driver.get("https://qa-mesto.praktikum-services.ru/")

# здесь добавь свой предыдущий код для добавления куки
driver.add_cookie({'name': 'my_first_cookie', 'value': '15'})

# а теперь измени значение куки
driver.delete_cookie('my_first_cookie')
driver.add_cookie({'name': 'my_first_cookie', 'value': '25'})

# Проверь новое значение поля value для добавленной куки
assert driver.get_cookie('my_first_cookie')['value'] == '25'

driver.quit()
