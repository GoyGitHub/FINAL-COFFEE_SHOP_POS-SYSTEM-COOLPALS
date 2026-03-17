import os
from datetime import datetime

def generate_receipt_number(order_id):
    now = datetime.now()
    return f"RCPT-{now.strftime('%Y%m%d')}-{order_id}"

def generate_receipt_file(order_number, items, total, payment_method):
    # Create receipts folder if not exists
    folder = "receipts"
    if not os.path.exists(folder):
        os.makedirs(folder)

    filename = os.path.join(folder, f"{order_number}.txt")

    try:
        # Use UTF-8 encoding to support Philippine Peso symbol
        with open(filename, "w", encoding='utf-8') as f:
            f.write("=" * 50 + "\n")
            f.write("         COOLPALS COFFEE SHOP\n")
            f.write("            Receipt\n")
            f.write("=" * 50 + "\n\n")
            
            f.write(f"Receipt #:  {order_number}\n")
            f.write(f"Date/Time:  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Payment:    {payment_method}\n")
            f.write("-" * 50 + "\n\n")
            
            f.write("ITEMS PURCHASED:\n")
            f.write("-" * 50 + "\n")
            
            item_total = 0
            for item in items:
                name = item['name']
                quantity = int(item['quantity'])
                price = float(item['price'])
                subtotal = price * quantity
                item_total += subtotal
                
                f.write(f"{name}\n")
                options = item.get("options") or {}
                if isinstance(options, dict) and options:
                    opt_parts = []
                    if options.get("size"):
                        opt_parts.append(f"Size: {options.get('size')}")
                    if options.get("temperature"):
                        opt_parts.append(f"{options.get('temperature')}")
                    if options.get("sugar"):
                        opt_parts.append(f"Sugar: {options.get('sugar')}")
                    addons = options.get("addons") or []
                    if isinstance(addons, list) and addons:
                        opt_parts.append("Add-ons: " + ", ".join([str(a) for a in addons if a]))
                    if options.get("addons_total"):
                        try:
                            opt_parts.append(f"Add-ons total: PHP {float(options.get('addons_total')):.2f}")
                        except Exception:
                            pass
                    if opt_parts:
                        f.write("  " + " | ".join(opt_parts) + "\n")
                f.write(f"  Qty: {quantity:>3} x PHP {price:>8.2f} = PHP {subtotal:>10.2f}\n")
            
            f.write("-" * 50 + "\n")
            f.write(f"TOTAL AMOUNT:       PHP {float(total):>10.2f}\n")
            f.write("=" * 50 + "\n")
            f.write("Thank you for your purchase!\n")
            f.write("Please visit us again soon!\n")
            f.write("=" * 50 + "\n")
        
        print(f"✓ Receipt generated: {filename}")
    except Exception as e:
        print(f"❌ Error generating receipt: {e}")