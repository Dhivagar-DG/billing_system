# CONTENT = """
#   <style>
#     table {{
#       border-collapse: collapse;
#       width: 100%;
#       margin-top: 10px;
#     }}
#     table, th, td {{
#       border: 1px solid white;
#       padding: 8px 12px;
#       text-align: center;
#     }}
#     th {{
#       background-color: #f2f2f2;
#     }}
#     .card {{
#       border: 1px solid #ddd;
#       padding: 16px;
#       margin: 16px 0;
#       border-radius: 8px;
#       background-color: #fafafa;
#     }}
#     h3 {{
#       margin-top: 0;
#       margin-bottom: 12px;
#     }}
#     p, li {{
#       font-size: 14px;
#       margin: 6px 0;
#     }}
#   </style>
#   <div class="card">
#     <h3>Bill Generated</h3>
#     <p><strong>Purchase #{id}</strong> | {date}</p>
#     <p><strong>Customer:</strong> {email_id}</p>
#   </div>

#   <div class="card">
#     <h3>Bill Section</h3>
#     <table>
#       <thead>
#         <tr>
#           <th>Product ID</th>
#           <th>Product Name</th>
#           <th>Unit Price</th>
#           <th>Quantity</th>
#           <th>Purchase Price</th>
#           <th>Tax % for item</th>
#           <th>Tax Payable for item</th>
#           <th>Total price of the item</th>
#         </tr>
#       </thead>
#       <tbody>
#         {rows}
#       </tbody>
#     </table>
#   </div>

#   <div class="card">
#     <h3>Summary</h3>
#     <p>Total price without tax: <strong>₹{total_price_without_tax}</strong></p>
#     <p>Total tax payable: <strong>₹{total_tax}</strong></p>
#     <p>Net price of the purchased item: <strong>₹{net_price}</strong></p>
#     <p>Rounded down value of the purchased items net price: 
#       <strong>₹{rounded_price}</strong></p>
#     <p>Balance payable to the customer: <strong>₹{balance}</strong></p>
#     <br>
#     <br>
#     <hr>
#     <p>Balance Denomination:</p>
#     <ul>
#         {li}
#     </ul>
#   </div>
# """

CONTENT = """
  <div style="border:1px solid #ddd; padding:16px; margin:16px 0; border-radius:8px; background-color:#fafafa;">
    <h3 style="margin:0 0 12px 0;">Bill Generated</h3>
    <p><strong>Purchase #{id}</strong> | {date}</p>
    <p><strong>Customer:</strong> {email_id}</p>
  </div>

  <div style="border:1px solid #ddd; padding:16px; margin:16px 0; border-radius:8px; background-color:#fafafa;">
    <h3 style="margin:0 0 12px 0;">Bill Section</h3>
    <table style="border-collapse:collapse; width:100%; margin-top:10px;">
      <thead>
        <tr>
          <th style="border:1px solid #333; padding:8px 8px; background-color:#f2f2f2;">Product ID</th>
          <th style="border:1px solid #333; padding:8px 8px; background-color:#f2f2f2;">Product Name</th>
          <th style="border:1px solid #333; padding:8px 8px; background-color:#f2f2f2;">Unit Price</th>
          <th style="border:1px solid #333; padding:8px 8px; background-color:#f2f2f2;">Quantity</th>
          <th style="border:1px solid #333; padding:8px 8px; background-color:#f2f2f2;">Purchase Price</th>
          <th style="border:1px solid #333; padding:8px 8px; background-color:#f2f2f2;">Tax % for item</th>
          <th style="border:1px solid #333; padding:8px 8px; background-color:#f2f2f2;">Tax Payable for item</th>
          <th style="border:1px solid #333; padding:8px 8px; background-color:#f2f2f2;">Total price of the item</th>
        </tr>
      </thead>
      <tbody>
        {rows}
      </tbody>
    </table>
  </div>

  <div style="border:1px solid #ddd; padding:16px; margin:16px 0; border-radius:8px; background-color:#fafafa;">
    <h3 style="margin:0 0 12px 0;">Summary</h3>
    <p>Total price without tax: <strong>₹{total_price_without_tax}</strong></p>
    <p>Total tax payable: <strong>₹{total_tax}</strong></p>
    <p>Net price of the purchased item: <strong>₹{net_price}</strong></p>
    <p>Rounded down value of the purchased items net price: 
      <strong>₹{rounded_price}</strong></p>
    <p>Balance payable to the customer: <strong>₹{balance}</strong></p>
    <br>
    <hr>
    <p><strong>Balance Denomination:</strong></p>
    <ul>
        {li}
    </ul>
  </div>
"""
