# Build and deploy MLOps Web App
#### A beginner’s guide to train and deploy machine learning pipelines onto Azure Cloud Services

## Steps:
1) Azure Container Registry
If you don't have a Microsoft Azure account or haven't used it before, you can sign up for free. When you sign up for the first time you get a free credit for the first 30 days. You can utilize that credit to build and deploy a web app on Azure. Once you sign up, follow these steps:

Login on https://portal.azure.com
Click on Create a Resource
Search for Container Registry and click on Create
Select Subscription, Resource group and Registry name (in our case: mlopsintro.azurecr.io is our registry name)

2) Build Docker Image
   docker build -t pycaret.azurecr.io/pycaret-insurance:latest .

3) Run Docker Container
   docker run -d -p 5000:5000 mlopsintro.azurecr.io/pycaret-insurance

- Note make sure you are logged into Azure CLI in terminal

5) Authenticate Azure Credentials
   docker login mlopsintro.azurecr.io

6) Push Docker container to Azure Contianer Registry
   docker push pycaret.azurecr.io/pycaret-insurance:latest

7) Create Azure Web App

To create a web app on Azure, follow these steps:

- Login on the Azure portal
- Click on create a resource
- Search for the web app and click on create
- Link your ACR image to your application
- Create Network and Subnet
