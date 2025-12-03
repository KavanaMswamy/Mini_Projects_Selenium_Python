#Fill and Submit the form

from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

service=Service("C:/Users/surya/Downloads/chromedriver-win64/chromedriver-win64/chromedriver.exe")  #creates service object
driver=webdriver.Chrome(service=service)    #initialize chrome using service object

driver.get("https://www.techlistic.com/p/selenium-practice-form.html")
driver.maximize_window()    #Maximize browser window so evrything is clearly visible

wait=WebDriverWait(driver,10)   #wait upto 10s for elements before failing

first_name=wait.until(EC.visibility_of_element_located((By.NAME,"firstname")))  #wait for firstname field becomes visible
first_name.send_keys("kavana")  #enter the data

last_name=driver.find_element(By.NAME,"lastname")   #locating last name element
last_name.send_keys("KM")   #enter the data

driver.find_element(By.ID,"sex-1").click()  #locating gender element - Female

driver.find_element(By.ID,"exp-2").click()  #locating 3 years of experience

driver.find_element(By.ID,"datepicker").send_keys("17/11/2025") #locating date field and entering the data

def click_element(by, value):   #Creating reusable function
    element = WebDriverWait(driver, 10).until(     #wait until the element is clickable(visible+enabled)
        EC.element_to_be_clickable((by, value))
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", element)    #scroll so the element appears at the top of the page- because ads hide it in this webpage
    element.click() #Finally performs click after waiting.scrolling and making sure nothing is blocking it

click_element(By.ID, "profession-1")    #Calling click_element function to fill profession

driver.find_element(By.ID,"tool-2").click() #Locating tools used section which is selenium webdriver

continent=Select(driver.find_element(By.ID,"continents"))   #select the continents dropdown
continent.select_by_visible_text("Asia")    #Select the Asia continent in the visible data

commands=Select(driver.find_element(By.ID,"selenium_commands")) #select the selenium commands dropdown
commands.select_by_visible_text("Browser Commands") #Selecting multiple data - beacuse the box supports multiselect
commands.select_by_visible_text("Navigation Commands")

driver.find_element(By.ID, "photo").send_keys("C:/Users/surya/Desktop/Sample.png")  #Upload an image

submit_button=driver.find_element(By.ID,"submit")   #After all data entered - locate the submit buttom
submit_button.click()   #click on submit

time.sleep(2)   #optional wait

print("Form Submitted Successfully")    #Displays this for the user at console

driver.quit()   #Browser closed