import customtkinter as ctk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import csv
from reportlab.pdfgen import canvas
from datetime import datetime

# =====================================
# AWS Sample Pricing
# =====================================

EC2_PRICE = 0.0116
S3_PRICE = 0.023
RDS_PRICE = 0.017
TRANSFER_PRICE = 0.09

# =====================================
# Theme
# =====================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# =====================================
# Window
# =====================================

app = ctk.CTk()
app.title("Cloud Cost Estimator Dashboard")
app.geometry("1280x720")
app.minsize(1200,700)

TITLE_FONT=("Segoe UI",30,"bold")
CARD_FONT=("Segoe UI",18,"bold")
TEXT_FONT=("Segoe UI",14)

# =====================================
# Header
# =====================================

header=ctk.CTkFrame(
    app,
    height=70,
    corner_radius=15
)

header.pack(
    fill="x",
    padx=20,
    pady=20
)

title=ctk.CTkLabel(
    header,
    text="☁ Cloud Cost Estimator Dashboard",
    font=TITLE_FONT
)

title.pack(
    side="left",
    padx=20,
    pady=15
)

subtitle=ctk.CTkLabel(
    header,
    text="Estimate AWS Monthly Cloud Cost",
    font=("Segoe UI",15)
)

subtitle.pack(
    side="right",
    padx=20
)

# =====================================
# Main Area
# =====================================

main=ctk.CTkFrame(app)

main.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)

left=ctk.CTkFrame(
    main,
    width=430,
    corner_radius=15
)

left.pack(
    side="left",
    fill="y",
    padx=15,
    pady=15
)

left.pack_propagate(False)

right=ctk.CTkFrame(
    main,
    corner_radius=15
)

right.pack(
    side="right",
    fill="both",
    expand=True,
    padx=15,
    pady=15
)

# =====================================
# Left Title
# =====================================

ctk.CTkLabel(
    left,
    text="AWS Service Usage",
    font=("Segoe UI",22,"bold")
).pack(
    pady=20
)

# =====================================
# EC2
# =====================================

ctk.CTkLabel(
    left,
    text="💻 EC2 Running Hours",
    font=TEXT_FONT
).pack(
    anchor="w",
    padx=25
)

ec2_entry=ctk.CTkEntry(
    left,
    width=340,
    height=38,
    placeholder_text="Example : 720"
)

ec2_entry.pack(
    pady=10
)

# =====================================
# S3
# =====================================

ctk.CTkLabel(
    left,
    text="💾 S3 Storage (GB)",
    font=TEXT_FONT
).pack(
    anchor="w",
    padx=25
)

s3_entry=ctk.CTkEntry(
    left,
    width=340,
    height=38,
    placeholder_text="Example : 100"
)

s3_entry.pack(
    pady=10
)

# =====================================
# RDS
# =====================================

ctk.CTkLabel(
    left,
    text="🗄 RDS Running Hours",
    font=TEXT_FONT
).pack(
    anchor="w",
    padx=25
)

rds_entry=ctk.CTkEntry(
    left,
    width=340,
    height=38,
    placeholder_text="Example : 720"
)

rds_entry.pack(
    pady=10
)

# =====================================
# Transfer
# =====================================

ctk.CTkLabel(
    left,
    text="🌐 Data Transfer (GB)",
    font=TEXT_FONT
).pack(
    anchor="w",
    padx=25
)

transfer_entry=ctk.CTkEntry(
    left,
    width=340,
    height=38,
    placeholder_text="Example : 50"
)

transfer_entry.pack(
    pady=10
)
# =====================================
# RIGHT PANEL TITLE
# =====================================

ctk.CTkLabel(
    right,
    text="Cost Summary",
    font=("Segoe UI",22,"bold")
).pack(
    pady=20
)

# =====================================
# SUMMARY FRAME
# =====================================

summary_frame = ctk.CTkFrame(
    right,
    corner_radius=15
)

summary_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

# =====================================
# COST LABELS
# =====================================

ec2_label = ctk.CTkLabel(
    summary_frame,
    text="💻 EC2 Cost : $0.00",
    font=("Segoe UI",18,"bold")
)

ec2_label.pack(
    anchor="w",
    padx=20,
    pady=10
)

s3_label = ctk.CTkLabel(
    summary_frame,
    text="💾 S3 Cost : $0.00",
    font=("Segoe UI",18,"bold")
)

s3_label.pack(
    anchor="w",
    padx=20,
    pady=10
)

rds_label = ctk.CTkLabel(
    summary_frame,
    text="🗄 RDS Cost : $0.00",
    font=("Segoe UI",18,"bold")
)

rds_label.pack(
    anchor="w",
    padx=20,
    pady=10
)

transfer_label = ctk.CTkLabel(
    summary_frame,
    text="🌐 Transfer Cost : $0.00",
    font=("Segoe UI",18,"bold")
)

transfer_label.pack(
    anchor="w",
    padx=20,
    pady=10
)

total_label = ctk.CTkLabel(
    summary_frame,
    text="💰 TOTAL : $0.00",
    font=("Segoe UI",24,"bold"),
    text_color="#3B82F6"
)

total_label.pack(
    anchor="w",
    padx=20,
    pady=20
)

# =====================================
# CHART AREA
# =====================================

chart_frame = ctk.CTkFrame(
    right,
    corner_radius=15
)

chart_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=15
)

# =====================================
# CALCULATE FUNCTION
# =====================================

def calculate_cost():

    try:

        ec2 = float(ec2_entry.get() or 0)
        s3 = float(s3_entry.get() or 0)
        rds = float(rds_entry.get() or 0)
        transfer = float(transfer_entry.get() or 0)

    except ValueError:

        messagebox.showerror(
            "Input Error",
            "Please enter numeric values only."
        )

        return

    ec2_cost = ec2 * EC2_PRICE
    s3_cost = s3 * S3_PRICE
    rds_cost = rds * RDS_PRICE
    transfer_cost = transfer * TRANSFER_PRICE

    total = (
        ec2_cost
        + s3_cost
        + rds_cost
        + transfer_cost
    )

    ec2_label.configure(
        text=f"💻 EC2 Cost : ${ec2_cost:.2f}"
    )

    s3_label.configure(
        text=f"💾 S3 Cost : ${s3_cost:.2f}"
    )

    rds_label.configure(
        text=f"🗄 RDS Cost : ${rds_cost:.2f}"
    )

    transfer_label.configure(
        text=f"🌐 Transfer Cost : ${transfer_cost:.2f}"
    )

    total_label.configure(
        text=f"💰 TOTAL : ${total:.2f}"
    )

    status.configure(
    text=f"Estimated Monthly Cost : ${total:.2f}")

    # =====================================
# DRAW PIE CHART
# =====================================

    # Remove previous chart
    for widget in chart_frame.winfo_children():
        widget.destroy()

    services = ["EC2", "S3", "RDS", "Transfer"]
    values = [ec2_cost, s3_cost, rds_cost, transfer_cost]

    fig, ax = plt.subplots(figsize=(4.5, 4.5))

    if sum(values) > 0:
        ax.pie(
            values,
            labels=services,
            autopct="%1.1f%%",
            startangle=90
        )
    else:
        ax.text(
            0.5,
            0.5,
            "No Data",
            ha="center",
            va="center",
            fontsize=16
        )

    ax.set_title("AWS Cost Distribution")

    chart = FigureCanvasTkAgg(
        fig,
        master=chart_frame
    )

    chart.draw()

    chart.get_tk_widget().pack(
        fill="both",
        expand=True
    )

# =====================================
# RESET FUNCTION
# =====================================

def reset():

    ec2_entry.delete(0, "end")
    s3_entry.delete(0, "end")
    rds_entry.delete(0, "end")
    transfer_entry.delete(0, "end")

    ec2_label.configure(
        text="💻 EC2 Cost : $0.00"
    )

    s3_label.configure(
        text="💾 S3 Cost : $0.00"
    )

    rds_label.configure(
        text="🗄 RDS Cost : $0.00"
    )

    transfer_label.configure(
        text="🌐 Transfer Cost : $0.00"
    )

    total_label.configure(
        text="💰 TOTAL : $0.00"
    )

    for widget in chart_frame.winfo_children():
        widget.destroy()

    pdf_btn = ctk.CTkButton(
    button_frame,
    text="📄 Export PDF",
    width=320,
    height=45,
    command=export_pdf)

    pdf_btn.pack(pady=8)

    csv_btn = ctk.CTkButton(
    button_frame,
    text="💾 Export CSV",
    width=320,
    height=45,
    command=export_csv)

    csv_btn.pack(pady=8)

    bar_btn = ctk.CTkButton(
    button_frame,
    text="📊 Bar Chart",
    width=320,
    height=45,
    command=show_bar_chart
)

    bar_btn.pack(pady=8)

    status.configure(
    text="Ready")

# =====================================
# BUTTONS
# =====================================

button_frame = ctk.CTkFrame(
    left,
    fg_color="transparent"
)

button_frame.pack(
    pady=30
)

calculate_btn = ctk.CTkButton(
    button_frame,
    text="💰 Calculate Cost",
    width=340,
    height=48,
    corner_radius=12,
    font=("Segoe UI",16,"bold"),
    command=calculate_cost
)

calculate_btn.pack(
    pady=8
)

reset_btn = ctk.CTkButton(
    button_frame,
    text="🔄 Reset",
    width=320,
    height=45,
    command=reset
)

reset_btn.pack(
    pady=8
)

# =====================================
# FOOTER
# =====================================

footer = ctk.CTkLabel(
    app,
    text="Cloud Cost Estimator • Python • CustomTkinter • Matplotlib",
    font=("Segoe UI", 12)
)

footer.pack(
    pady=10
)


# =====================================
# STATUS BAR
# =====================================

status = ctk.CTkLabel(
    app,
    text="Ready",
    font=("Segoe UI", 13),
    anchor="w"
)

status.pack(
    fill="x",
    padx=15,
    pady=(0,10)
)

app.mainloop()

# =====================================
# EXPORT TO PDF
# =====================================

def export_pdf():

    try:

        ec2 = float(ec2_entry.get() or 0)
        s3 = float(s3_entry.get() or 0)
        rds = float(rds_entry.get() or 0)
        transfer = float(transfer_entry.get() or 0)

    except ValueError:

        messagebox.showerror(
            "Error",
            "Calculate the cost first."
        )

        return

    ec2_cost = ec2 * EC2_PRICE
    s3_cost = s3 * S3_PRICE
    rds_cost = rds * RDS_PRICE
    transfer_cost = transfer * TRANSFER_PRICE

    total = (
        ec2_cost +
        s3_cost +
        rds_cost +
        transfer_cost
    )

    pdf = canvas.Canvas("AWS_Cost_Report.pdf")

    pdf.setFont("Helvetica-Bold",18)
    pdf.drawString(
        180,
        800,
        "AWS Cloud Cost Report"
    )

    pdf.setFont("Helvetica",12)

    pdf.drawString(70,740,f"Date : {datetime.now()}")

    pdf.drawString(
        70,
        700,
        f"EC2 Cost : ${ec2_cost:.2f}"
    )

    pdf.drawString(
        70,
        675,
        f"S3 Cost : ${s3_cost:.2f}"
    )

    pdf.drawString(
        70,
        650,
        f"RDS Cost : ${rds_cost:.2f}"
    )

    pdf.drawString(
        70,
        625,
        f"Transfer Cost : ${transfer_cost:.2f}"
    )

    pdf.setFont(
        "Helvetica-Bold",
        15
    )

    pdf.drawString(
        70,
        580,
        f"TOTAL COST : ${total:.2f}"
    )

    pdf.save()

    messagebox.showinfo(
        "Success",
        "PDF exported successfully."
    )

    status.configure(
    text="PDF exported successfully.")


# =====================================
# EXPORT CSV
# =====================================

def export_csv():

    try:

        ec2 = float(ec2_entry.get() or 0)
        s3 = float(s3_entry.get() or 0)
        rds = float(rds_entry.get() or 0)
        transfer = float(transfer_entry.get() or 0)

    except ValueError:

        messagebox.showerror(
            "Error",
            "Calculate the cost first."
        )

        return

    ec2_cost = ec2 * EC2_PRICE
    s3_cost = s3 * S3_PRICE
    rds_cost = rds * RDS_PRICE
    transfer_cost = transfer * TRANSFER_PRICE

    total = (
        ec2_cost +
        s3_cost +
        rds_cost +
        transfer_cost
    )

    with open(
        "AWS_Cost_Report.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Service","Cost ($)"]
        )

        writer.writerow(
            ["EC2",ec2_cost]
        )

        writer.writerow(
            ["S3",s3_cost]
        )

        writer.writerow(
            ["RDS",rds_cost]
        )

        writer.writerow(
            ["Transfer",transfer_cost]
        )

        writer.writerow(
            ["TOTAL",total]
        )

    messagebox.showinfo(
        "Success",
        "CSV exported successfully."
    )

    status.configure(
    text="CSV exported successfully.")


# =====================================
# BAR CHART
# =====================================

def show_bar_chart():

    try:

        ec2 = float(ec2_entry.get() or 0)
        s3 = float(s3_entry.get() or 0)
        rds = float(rds_entry.get() or 0)
        transfer = float(transfer_entry.get() or 0)

    except ValueError:

        messagebox.showerror(
            "Error",
            "Enter valid numbers."
        )

        return

    ec2_cost = ec2 * EC2_PRICE
    s3_cost = s3 * S3_PRICE
    rds_cost = rds * RDS_PRICE
    transfer_cost = transfer * TRANSFER_PRICE

    plt.figure(figsize=(6,4))

    plt.bar(
        ["EC2","S3","RDS","Transfer"],
        [
            ec2_cost,
            s3_cost,
            rds_cost,
            transfer_cost
        ]
    )

    plt.title("AWS Service Cost Comparison")

    plt.ylabel("Cost ($)")

    plt.show()

