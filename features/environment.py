from selenium import webdriver
from selenium.webdriver.edge.options import Options
import os

def start_driver(context):
    print('-----------starting webdriver----------------')
    
    download_dir = os.path.join(os.getcwd(), 'downloads')
    edge_options = Options()
    prefs = {
        "download.default_directory": download_dir, #Establece la carpeta de descarga
        "download.prompt_for_download": False, #No mostrar cuadro de dialogo de descarga
        "directory_upgrade": True, #Permitir actualizaciones del directorio
        "safebrowsing.enabled": True #Desactivar la proteccion de navegacion segura
    }

    edge_options.add_experimental_option("prefs",prefs)
   
    context.driver = webdriver.Edge(options = edge_options)
    context.driver.maximize_window()

def quit_driver(context):
    if context.driver:
        context.driver.quit()

def before_all(context):
    print('initial call')
    start_driver(context)

def after_all(context):
    quit_driver(context)
    