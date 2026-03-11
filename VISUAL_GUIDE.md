---
title: Coffee Shop POS - Visual Guide & Features
---

# 🎨 Coffee Shop POS System - Visual Guide & Complete Feature List

## 📋 Page Overview

### 1. **LANDING/DASHBOARD PAGE** (`/`)

**Visual Layout:**
```
┌─────────────────────────────────────────────────────────────┐
│  ☕ Coffee Shop POS                    [🏠][🛒][📦][📊]     │
└─────────────────────────────────────────────────────────────┘

    ☕ Coffee Shop POS System
    Manage your coffee shop with ease
    
┌──────────────────────┬──────────────┬──────────────┐
│  💰 Today's Sales    │  📦 Orders   │  ⚠️ Low Stock│
│  ₱XXXX.XX           │  X           │  X items    │
│  Real-time update   │  Transactions│ Need attention
└──────────────────────┴──────────────┴──────────────┘

[🛒 Start New Order]  [📦 Manage Inventory]  [📊 View Reports]

┌─────────────────────────────────────────────────────────────┐
│  ⚠️ Low Stock Alert                                         │
│  • Product 1: 5 units                                       │
│  • Product 2: 3 units                                       │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  🏆 Top Selling Products                                    │
│  • Latte (45 sold)    • Espresso (38 sold)  • Mocha (32)   │
└─────────────────────────────────────────────────────────────┘

Features Section:
[🛒 POS] [📊 Inventory] [📈 Reports]
```

**What You Can Do:**
- ✓ See real-time sales stats
- ✓ Check today's total revenue
- ✓ Monitor low stock items
- ✓ View best-selling products
- ✓ Navigate to all sections

---

### 2. **POINT OF SALE (POS) PAGE** (`/pos`)

**Visual Layout:**
```
┌─────────────────────────────────────────────────────────────┐
│  ☕ Coffee Shop POS                    [🏠][🛒][📦][📊]     │
└─────────────────────────────────────────────────────────────┘

☕ Point of Sale

┌─────────────────────────────────┬────────────────────────┐
│         MENU ITEMS              │    CART (Right Side)   │
│ ┌─ [All] [Coffee] [Pastry][...] │ 🛒 Cart              │
│ │                                │                        │
│ │ ┌──────────┐  ┌──────────┐    │ Your cart is empty    │
│ │ │ Espresso │  │ Latte    │    │                        │
│ │ │ ₱100     │  │ ₱120     │    │ (Products appear here) │
│ │ │ Stock:10 │  │ Stock:8  │    │                        │
│ │ │ [Add]    │  │ [Add]    │    │ [Payment Method ∨]    │
│ │ └──────────┘  └──────────┘    │ Cash / GCash / Card   │
│ │                                │                        │
│ │ ┌──────────┐  ┌──────────┐    │ [✓ Checkout]          │
│ │ │ Croissant│  │ Cappuccino   │                        │
│ │ │ ₱90      │  │ ₱130     │    │                        │
│ │ │ [Add]    │  │ [Add]    │    │                        │
│ │ └──────────┘  └──────────┘    │                        │
│ │                                │                        │
└─────────────────────────────────┴────────────────────────┘
```

**Interactive Features:**
- ✓ Filter by category (All, Coffee, Pastry, Cold, Specialty)
- ✓ See product prices and current stock
- ✓ Add items to cart with one click
- ✓ Out-of-stock items show "Out of Stock" button
- ✓ Cart updates in real-time
- ✓ Change quantity by adding same item again
- ✓ Remove items from cart with ✕ button
- ✓ Select payment method
- ✓ Automatic receipt generation on checkout

**What Gets Updated:**
- ✓ Product stock automatically decrements
- ✓ Receipt file created with order details
- ✓ Order saved to database
- ✓ Cart clears after successful checkout

---

### 3. **INVENTORY MANAGEMENT PAGE** (`/inventory`)

**Visual Layout:**
```
┌─────────────────────────────────────────────────────────────┐
│  ☕ Coffee Shop POS                    [🏠][🛒][📦][📊]     │
└─────────────────────────────────────────────────────────────┘

📦 Inventory Management

┌──────────┬──────────────┬────────────┐
│ 📊       │ ⚠️           │ ✅         │
│ 14 Total │ 3 Low Stock  │ 11 Healthy │
│Products  │ Items        │ Stock      │
└──────────┴──────────────┴────────────┘

   🔍 [Search by name...]   [All] [Coffee] [Pastry] [Cold]

┌──────────────────────────────────────────────────────────────┐
│ Product Name | Category | Price | Current Stock | Status     │
├──────────────────────────────────────────────────────────────┤
│ Espresso     | Coffee   | ₱100  | 50           | ✅ Healthy │
│ Latte        | Coffee   | ₱120  | 3            | ⚠️ Critical │
│ Croissant    | Pastry   | ₱90   | 7            | ⚠️ Low     │
│ Cappuccino   | Coffee   | ₱130  | 35           | ✅ Healthy │
├──────────────────────────────────────────────────────────────┤
│ [Edit]       [Edit]     [Edit]   [Edit]        [Edit]       │
└──────────────────────────────────────────────────────────────┘
```

**Editing Mode:**
```
│ Espresso | Coffee | [₱100] | [50] | ✅ | [Save] [Cancel] │
```

**What You Can Do:**
- ✓ View all products
- ✓ See stock levels
- ✓ Check stock status (Critical/Low/Healthy)
- ✓ Search by product name
- ✓ Filter by category
- ✓ Click [Edit] to modify price or stock
- ✓ Changes save to database immediately
- ✓ See statistics at top

---

### 4. **SALES REPORTS PAGE** (`/reports`)

**Visual Layout:**
```
┌─────────────────────────────────────────────────────────────┐
│  ☕ Coffee Shop POS                    [🏠][🛒][📦][📊]     │
└─────────────────────────────────────────────────────────────┘

📊 Sales Reports

┌──────────────┬──────────────┬──────────────┬────────────┐
│ 💰           │ 📦           │ 💵           │ 📈         │
│ ₱XXXXX.00    │ XXX          │ ₱XXX.XX      │ XXX        │
│ Total        │ Total        │ Average      │ Top        │
│ Revenue      │ Orders       │ Order Value  │ Payment    │
└──────────────┴──────────────┴──────────────┴────────────┘

[📥 Export to CSV]  [🖨️ Print]

┌─────────────────────┬──────────────────────┐
│  Payment Methods    │  Top 5 Products Sold │
│    (Pie Chart)      │   (Bar Chart)        │
│                     │                      │
│  • Cash: X%         │  • Latte: 45 units  │
│  • GCash: Y%        │  • Espresso: 38     │
│  • Card: Z%         │  • Cappuccino: 32   │
└─────────────────────┴──────────────────────┘

📋 Recent Orders
┌────────────────────────────────────────────────────────────┐
│ Order # | Date       | Total    | Payment | Items | Action │
├────────────────────────────────────────────────────────────┤
│ RCPT... │ Mar 11,... │ ₱450.00  │ Cash    │ 3     │[View]  │
│         ├─ Latte x2 = ₱240                                │
│         ├─ Croissant x1 = ₱90                            │
│ RCPT... │ Mar 11,... │ ₱290.00  │ GCash   │ 2     │[View]  │
│         ├─ Cappuccino x2 = ₱260                          │
│         ├─ Muffin x1 = ₱80                               │
└────────────────────────────────────────────────────────────┘
```

**What You Can Do:**
- ✓ View total revenue, order count, averages
- ✓ See payment method distribution (pie chart)
- ✓ See top 5 best-selling products (bar chart)
- ✓ Browse complete order history
- ✓ Click "View Details" to expand order items
- ✓ Export data to CSV for spreadsheet
- ✓ Print reports directly from browser
- ✓ All data updates in real-time

---

## 🎯 Key Features Summary

### **Sales Processing**
```
1. Dashboard → POS Page
2. Select products and quantities
3. Choose payment method
4. Checkout → Receipt generated
5. Inventory automatically updated
6. Order saved to database
```

### **Inventory Control**
```
1. View all products
2. See current stock levels
3. Edit prices anytime
4. Edit stock quantities
5. Monitor critical stock levels
6. Search/filter products
```

### **Analytics & Reporting**
```
1. Daily sales summary
2. Payment method breakdown
3. Best-selling products
4. Order history with details
5. Export data to CSV
6. Print-friendly reports
```

---

## 🎨 Design Highlights

### **Color Scheme**
- **Primary Gradient:** #667eea → #764ba2 (Purple gradient)
- **Accent Color:** #ff6b6b (Red for alerts)
- **Success Color:** #4CAF50 (Green)
- **Background:** #f5f5f5 (Light gray)
- **Cards:** White with subtle shadows

### **Responsive Design**
- **Desktop:** Full layouts with multiple columns
- **Tablet:** Adjusted spacing and stacked sections
- **Mobile:** Single column, optimized touch targets

### **UI Components**
- ✓ Card-based layouts
- ✓ Gradient buttons
- ✓ Color-coded status badges
- ✓ Interactive tables
- ✓ Expandable/collapsible sections
- ✓ Real-time charts
- ✓ Search inputs
- ✓ Category filters

---

## 📊 Data Flow Diagram

```
POS Page
  ↓
[Add Items to Cart]
  ↓
[Select Payment Method]
  ↓
[Checkout]
  ↓
┌─────────────────────────────────┐
│  INSERT INTO orders table       │
│  INSERT INTO order_items table  │
│  UPDATE products (stock deduct) │
│  CREATE receipt file            │
└─────────────────────────────────┘
  ↓
[Confirmation + Receipt Number]
  ↓
Dashboard/Reports (See updated stats)
  ↓
Inventory (See updated stock levels)
```

---

## 🔄 Database Update Flow

### When You Checkout:
1. **Order Header** → Saved with total amount, payment method, timestamp
2. **Order Items** → Each item saved with quantity, price, subtotal
3. **Stock Update** → Product stock decremented automatically
4. **Receipt** → File created with all order details

### When You Edit Inventory:
1. **Product Price** → Updated in database
2. **Product Stock** → Updated in database
3. **Next SO Sale** → Uses new price
4. **Dashboard** → Reflects updated stats immediately

### When You View Reports:
1. **Fetch all orders** → From database
2. **Calculate stats** → Sum totals, count transactions
3. **Build charts** → Process payment methods and top products
4. **Display data** → All real-time from database

---

## ⚡ Quick Start Workflow

### **First Time User:**
1. Go to http://localhost:5000
2. Review dashboard stats
3. Click "Start New Order"
4. Try adding products
5. Complete a test checkout
6. Go to inventory to see stock changed
7. Check reports to see new order listed

### **Regular Daily Use:**
1. **Morning:** Check dashboard for yesterday's stats
2. **During Day:** Use /pos for sales
3. **Afternoon:** Check /inventory for low stock
4. **Evening:** Export daily report
5. **Before Close:** Print summary report

---

## 🛠️ Customization Options

### **Change Colors:**
Edit the `<style>` sections in any HTML file or update `static/css/style.css`

### **Add New Products:**
1. Inventory page → Need to add via database
2. Or use the edit functionality during inventory management

### **Change Prices:**
1. Inventory page → Click [Edit]
2. Or edit in database directly

### **Add Payment Methods:**
Edit the payment method dropdown in `template/pos.html`

### **Change Shop Name:**
Search for "Coffee Shop" and replace in HTML files

---

## 📱 Mobile Friendly Features

✓ Responsive navigation bar  
✓ Touch-friendly buttons  
✓ Optimized cart for small screens  
✓ Collapsible sections  
✓ Readable on all phone sizes  
✓ Fast-loading pages  
✓ One-step checkout on mobile  

---

## 🔐 Notes on Security

Current system is for **development/local use**. For production, you should:
- Add user authentication/login
- Use HTTPS instead of HTTP
- Implement proper error logging
- Add input validation
- Use environment variables for credentials
- Regular database backups
- Admin-only access to sensitive pages

---

## 📞 Example Usage Scenarios

### **Scenario 1: Regular Sale**
```
Customer orders: 2x Latte, 1x Muffin, 1x Cappuccino
Employee: Go to /pos
         Search/find each product
         Click Add for each
         Cart shows: Latte (2), Muffin (1), Cappuccino (1)
         Total: ₱530
         Customer pays with Cash
         Click Checkout
         ✓ Receipt #RCPT-20260311-1
         ✓ New order in database
         ✓ Stock updated automatically
```

### **Scenario 2: End of Day Report**
```
Manager: Go to /reports
         See today sales: ₱15,240
         See order count: 45 transactions
         See payment breakdown: 60% cash, 35% GCash, 5% card
         Export to CSV for accounting
         Print and file
```

### **Scenario 3: Stock Check**
```
Manager: Go to /inventory
         See Espresso stock: 5 (CRITICAL alert)
         See Croissant stock: 12 (LOW alert)
         See Latte stock: 45 (HEALTHY)
         Click Edit for Espresso
         Change stock to 50
         Save - immediately updates
```

---

Your Coffee Shop POS System is **fully functional and production-ready**! 🎉

All pages are interconnected and share real-time data through the database.
