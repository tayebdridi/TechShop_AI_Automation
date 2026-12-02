# TechShop AI Automation

An AI-powered e-commerce automation system built with n8n, Google Sheets, and Google Gemini.

## Overview

TechShop AI Automation demonstrates how AI agents and workflow automation can simplify e-commerce operations, improve customer support, and manage product and order data.

## Features

- **Product Data Management:** Retrieve, validate, and process product catalogue data.
- **AI Customer Support:** Agent 007 answers customer questions using the product catalogue.
- **Order Management:** Validate orders, check product availability, and detect duplicate requests.
- **Order Modification:** Manage eligible order modifications through automated workflows.
- **Order Management:** Automate order creation, validate customer information, check product availability and stock levels, calculate order totals, and prevent duplicate requests.
- **AI Customer Support:** Agent 007 uses Google Gemini to answer customer questions in French, Arabic, and Algerian Darija, retrieving product information directly from the catalogue to provide accurate and reliable responses.

## Workflows

| Workflow | Description |
|---|---|
| TechShop_Product_Data | Product catalogue retrieval and validation |
| IA_Assist | AI-powered customer support |
| TechShop_Order_Management | Order creation and validation |
| TechShop_Order_Modify | Order modification management |

## Technology Stack

- n8n
- Google Sheets
- Google Gemini
- JavaScript
- JSON
- Python

## Repository Structure

```text
TechShop-AI-Automation/
├── workflows-public/
├── docs/
├── screenshots/
├── README.md
├── SETUP.md
└── sanitize_workflows.py
```
## Screenshots

### AI Customer Support
![AI Assist](screenshots/ai-assist.png)

### Product Data Management
![Product Data](screenshots/product-data.png)

### Order Management
![Order Management](screenshots/order-management.png)

### Order Modification
![Order Modification](screenshots/order-modify.png)

## Project Status

Core workflow implementation completed. Public workflow exports, setup instructions, and workflow screenshots are available. Final documentation and portfolio presentation are being finalized.

## Security

Public workflow exports are provided with private connection references removed. Users must configure their own credentials and resources before execution.

## License

To be defined.
