
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Forecast Dashboard",layout="wide")

st.title("Sales Forecast Dashboard")

uploaded=st.file_uploader("Upload train.csv",type=["csv"])

if uploaded:
    df=pd.read_csv(uploaded,parse_dates=["Order Date","Ship Date"])
    df["Year"]=df["Order Date"].dt.year
    df["Month"]=df["Order Date"].dt.to_period("M").astype(str)

    page=st.sidebar.selectbox("Page",[
        "Sales Overview",
        "Forecast Explorer",
        "Anomaly Report",
        "Product Demand Segments"
    ])

    if page=="Sales Overview":
        st.header("Sales Overview")
        yearly=df.groupby("Year")["Sales"].sum().reset_index()
        st.plotly_chart(px.bar(yearly,x="Year",y="Sales",title="Total Sales by Year"),use_container_width=True)

        monthly=df.groupby("Month")["Sales"].sum().reset_index()
        st.plotly_chart(px.line(monthly,x="Month",y="Sales",title="Monthly Sales Trend"),use_container_width=True)

        region=st.selectbox("Region",["All"]+sorted(df["Region"].unique().tolist()))
        category=st.selectbox("Category",["All"]+sorted(df["Category"].unique().tolist()))

        temp=df.copy()
        if region!="All":
            temp=temp[temp["Region"]==region]
        if category!="All":
            temp=temp[temp["Category"]==category]

        st.plotly_chart(px.bar(temp.groupby("Sub-Category")["Sales"].sum().reset_index(),
                               x="Sub-Category",y="Sales",
                               title="Filtered Sales"),use_container_width=True)

    elif page=="Forecast Explorer":
        st.header("Forecast Explorer")
        st.info("Replace this placeholder with your best model (Prophet/XGBoost) from Task 3.")
        seg=st.selectbox("Forecast By",["Category","Region"])
        horizon=st.slider("Forecast Horizon (Months)",1,3,3)
        st.write(f"Selected: {seg}, Horizon: {horizon} month(s)")
        st.metric("MAE","<Your MAE>")
        st.metric("RMSE","<Your RMSE>")
        st.line_chart(pd.DataFrame({"Forecast":[100,120,130][:horizon]}))

    elif page=="Anomaly Report":
        st.header("Anomaly Report")
        st.info("Use anomaly dataframe generated in Task 5.")
        st.line_chart(df.groupby("Order Date")["Sales"].sum())
        st.dataframe(pd.DataFrame({
            "Date":["Example"],
            "Sales":[0],
            "Reason":["Replace with detected anomalies"]
        }))

    elif page=="Product Demand Segments":
        st.header("Product Demand Segments")
        st.info("Replace with KMeans cluster output from Task 6.")
        st.scatter_chart(pd.DataFrame({"x":[1,2,3],"y":[3,2,4]}))
        st.dataframe(pd.DataFrame({
            "Sub-Category":["Example"],
            "Cluster":["Growing Demand"]
        }))
else:
    st.warning("Upload train.csv to begin.")
