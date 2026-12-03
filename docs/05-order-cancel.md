# TechShop Order Cancel

## 1. Overview

The **TechShop_Order_Cancel** workflow allows customers to cancel an existing order through a REST API webhook.

Before cancelling an order, the workflow verifies:
- The order ID.
- The customer's phone number.
- The current order status.

Only orders with the status `pending` can be cancelled.

When the cancellation is successful, the workflow updates the order status to `cancelled` in Google Sheets.

## 2. Workflow Architecture

The workflow follows this sequence:

1. Receive a cancellation request through a webhook.
2. Retrieve all orders from the Google Sheets `Orders` worksheet.
3. Find the order using the order ID and phone number.
4. Verify that the current status is `pending`.
5. If validation succeeds, update the order status to `cancelled`.
6. Return the appropriate JSON response.

## 3. Webhook Configuration

| Property | Value |
|---|---|
| HTTP Method | POST |
| Webhook Path | `techshop-cancel-order` |
| Response Mode | Using Respond to Webhook |
| Data Source | Google Sheets |
| Worksheet | Orders |

### Expected Request

```json
{
  "order_id": "TS-20261125-162520-FA53M",
  "phone": "CUSTOMER_PHONE"
}
```

The request must contain the order ID and the phone number associated with the order.

## 4. Order Verification

The JavaScript Code node retrieves the incoming request and searches the orders returned by Google Sheets.

The workflow checks two conditions:

- The submitted `order_id` must match an existing order.
- The submitted `phone` must match the phone number stored for that order.

If no matching order is found, the workflow returns:

```json
{
  "success": false,
  "status": "order_not_found",
  "message": "Commande introuvable. Vérifiez votre numéro de commande et votre téléphone."
}
```

## 5. Business Rules

The workflow only allows cancellation when:

```text
order_status = pending
```

If the order has another status, cancellation is rejected.

Example response:

```json
{
  "success": false,
  "status": "cancellation_not_allowed",
  "current_status": "cancelled",
  "message": "Cette commande ne peut pas être annulée."
}
```

This prevents customers from cancelling orders that have already been cancelled or whose status no longer permits cancellation.

## 6. Google Sheets Update

When all checks succeed, the Code node returns:

- `order_id`
- `row_number`
- `current_status`
- `status: ready_to_cancel`

The IF node checks the `success` property.

If it is true, the Google Sheets Update Row node updates the matching order using `order_id` as the matching column.

The updated field is:

```text
order_status = cancelled
```

The workflow does not delete the order. It preserves the existing order record and its information.

## 7. API Responses

### Successful cancellation

```json
{
  "success": true,
  "status": "cancelled",
  "order_id": "TS-20261125-162520-FA53M",
  "message": "Votre commande a été annulée avec succès."
}
```

### Error responses

| Status | Description |
|---|---|
| `order_not_found` | Order ID and phone number do not match an existing order |
| `cancellation_not_allowed` | The current order status does not allow cancellation |

## 8. Error Handling

The workflow returns structured JSON responses for unsuccessful requests.

It distinguishes between:
- An order that cannot be found or authenticated.
- An order whose current status does not allow cancellation.

The workflow preserves the order history by changing its status instead of deleting the record.

## 9. Summary

The **TechShop_Order_Cancel** workflow provides a controlled order cancellation mechanism.

It combines:
- Webhook-based REST API integration.
- Customer identity verification using order ID and phone number.
- Business-rule validation.
- Google Sheets data management.
- Structured JSON responses.

This workflow is part of the TechShop e-commerce automation system and complements the order creation and order modification workflows.