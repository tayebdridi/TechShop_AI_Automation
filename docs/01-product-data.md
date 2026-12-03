# TechShop Product Data

## 1. Overview

The `TechShop_Product_Data` workflow retrieves product records from Google Sheets, validates product information, determines stock availability, and generates customer-facing availability messages.

It serves as a reusable product catalogue workflow for other TechShop automations, including the AI Customer Support Agent.

## 2. Triggers

The workflow supports three execution methods:

- **Manual Trigger:** starts the workflow manually from n8n.
- **Schedule Trigger:** configured to run every two hours.
- **Execute Workflow Trigger:** allows another n8n workflow to invoke the product catalogue.

The workflow must be activated in n8n for its scheduled trigger to run automatically.

## 3. Data Source

Product records are retrieved using the Google Sheets node.

- Spreadsheet: TechShop product catalogue
- Worksheet: `Stock`
- Operation: Get Rows

The workflow retrieves the product records without applying filters at this stage.

## 4. Data Validation

The JavaScript node validates each product independently.

Required fields and rules:

| Field | Validation |
|---|---|
| `sku` | Required |
| `product` | Required |
| `price` | Must be a number greater than zero |
| `stock_quantity` | Must be a non-negative integer |

Invalid records throw an error and stop their respective execution path.

## 5. Availability Processing

After successful validation, the workflow adds:

- `status`: `available` or `unavailable`
- `last_updated`: current timestamp in ISO 8601 format
- `validated`: `true`

Availability is determined by stock quantity:

- Stock greater than zero: `available`
- Stock equal to zero: `unavailable`

## 6. Customer Messages

The workflow generates a message according to product availability.

**Available product:**

A message confirms availability and displays the product price and currency.

**Unavailable product:**

A message informs the customer that the product is currently unavailable.

The original product fields are preserved.

## 7. Workflow Output

Both availability branches connect to a Merge node.

The resulting product records contain the original product information, validation metadata, availability status, and customer-facing message.

## 8. Integrations

- n8n
- Google Sheets
- JavaScript

## 9. Role in the TechShop System

This workflow provides a reusable product data source for other automations.

It supports product information retrieval and helps the AI assistant provide catalogue-based responses instead of relying on invented product information.