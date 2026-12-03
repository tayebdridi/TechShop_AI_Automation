# TechShop Order Management

## Overview

The **TechShop Order Management** workflow handles incoming customer orders through an HTTP webhook. It validates order information, checks product availability against the catalogue, detects duplicate requests, calculates the order total, and stores accepted orders in Google Sheets.

## Workflow Trigger

- **Trigger:** HTTP POST Webhook
- **Production endpoint:** `/webhook/techshop-order`
- **Response format:** JSON

### Expected Input

| Field | Description |
|---|---|
| `request_id` | Unique identifier for the incoming request |
| `customer_name` | Customer's name |
| `phone` | Customer's phone number |
| `sku` | Product SKU |
| `quantity` | Requested quantity |

## Processing Steps

### 1. Input Validation

The workflow normalizes incoming data and validates the required fields:

- Request ID must not be empty.
- Customer name must not be empty.
- Phone number must not be empty.
- Product SKU must not be empty.
- Quantity must be a positive integer.

Invalid requests are rejected before catalogue processing.

### 2. Product Catalogue Lookup

The workflow calls the `TechShop_Product_Data` workflow to retrieve product information.

It searches for the requested product using its SKU.

### 3. Stock Availability Check

The workflow verifies that:

- The requested product exists.
- The available stock is sufficient for the requested quantity.

Orders involving an unknown product or insufficient stock are rejected.

### 4. Duplicate Request Detection

Before creating an order, the workflow searches the Google Sheets `Orders` worksheet using the incoming `request_id`.

If the request ID already exists, the workflow returns a duplicate response and does not create another order.

**Note:** Duplicate detection currently relies on `request_id` only. It does not identify repeated customer/product combinations submitted with different request IDs.

### 5. Order Creation

For valid requests, the workflow:

- Generates a unique order ID.
- Calculates the total price.
- Sets the initial order status to `pending`.
- Records customer, product, quantity, pricing, currency, and timestamp information.
- Appends the order to the Google Sheets `Orders` worksheet.

## Business Rules

- Product information is retrieved from the product catalogue.
- The requested quantity must be a positive integer.
- The requested quantity cannot exceed the available stock.
- A request ID already present in the Orders worksheet cannot create another order.
- Newly created orders receive the `pending` status.
- The total price is calculated automatically from unit price and quantity.

## Response Handling

| Scenario | Order Status | Success |
|---|---|---|
| Order successfully recorded | `pending` | `true` |
| Invalid input | `invalid` | `false` |
| Product not found or insufficient stock | `rejected` | `false` |
| Duplicate request | `duplicate` | `false` |
| Google Sheets recording error | `error` | `false` |

Successful responses include the order ID, customer name, product name, quantity, total price, currency, and confirmation message.

## Error Handling

The workflow handles:

- Missing or invalid input fields.
- Unknown product SKUs.
- Insufficient stock.
- Duplicate request IDs.
- Google Sheets append errors.

## Current Scope and Limitations

- Stock is checked but is not automatically decremented or reserved by this workflow.
- Duplicate detection is based on the request ID, not on customer and product combinations.
- Order modification and cancellation are handled by separate workflows.

## Technologies

- n8n
- HTTP Webhooks
- JavaScript
- Google Sheets
- Workflow-to-workflow execution
- JSON

## Related Workflows

- `TechShop_Product_Data`
- `TechShop_Order_Modify`
- `TechShop_Order_Cancel`
- `IA_Assist`