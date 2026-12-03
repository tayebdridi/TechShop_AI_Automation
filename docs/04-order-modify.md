# 04 — Order Modification Workflow

## 1. Overview

**Workflow:** `TechShop_Order_Modify`  
**Platform:** n8n  
**Trigger:** HTTP Webhook (POST)  
**Purpose:** Allow customers to modify the quantity of an existing order while ensuring order ownership, status, and stock availability.

This workflow enables customers to update the quantity of an existing TechShop order, provided that the order meets the required business conditions.

## 2. Workflow Architecture

The workflow follows these main steps:

1. Receive a modification request through an HTTP Webhook.
2. Validate the request parameters.
3. Retrieve the corresponding order from Google Sheets.
4. Verify the order exists.
5. Verify the customer's phone number.
6. Check whether the order is eligible for modification.
7. Retrieve the product's current stock information.
8. Calculate the updated total price.
9. Update the existing order in Google Sheets.
10. Return a JSON response.

## 3. Webhook Configuration

| Parameter | Value |
|---|---|
| HTTP Method | POST |
| Endpoint Path | `techshop-modify-order` |
| Response Mode | Using Respond to Webhook |
| Data Format | JSON |

### Expected Request

```json
{
  "order_id": "TS-20261125-162520-FA53M",
  "phone": "CUSTOMER_PHONE",
  "new_quantity": 3
}
```

The request contains the order identifier, the customer's phone number, and the requested new quantity.

## 4. Request Validation

The `Validate Modification Request` Code node validates:

- `order_id` must not be empty.
- `phone` must not be empty.
- `new_quantity` must be a positive integer.

Invalid requests are rejected before accessing the order records.

## 5. Order Verification

The workflow retrieves the order from the Google Sheets `Orders` worksheet using its `order_id`.

It performs two checks:

### Order existence

If no matching order is found, the workflow returns:

- Status: `order_not_found`
- HTTP response code: `404`

### Customer verification

The submitted phone number must match the phone number associated with the order.

If the numbers do not match, the workflow returns:

- Status: `unauthorized`
- HTTP response code: `403`

This prevents modifications using only an order identifier.

## 6. Business Rules

Only orders with the status `pending` can be modified.

Orders with any other status are rejected.

The workflow then retrieves the product record from the Google Sheets `Stock` worksheet using the order's SKU.

The requested quantity must not exceed the current available