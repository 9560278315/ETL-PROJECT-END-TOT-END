import dlt

@dlt.table
def DimDate_stg():
    df=spark.readStream.table("my_project_siyaram.silver.DimDate")
    return df


dlt.create_streaming_table("DimDate")
dlt.create_auto_cdc_flow(
  target = "DimDate",
  source = "DimDate_stg",
  keys = ["date_key"],
  sequence_by = "date",
  stored_as_scd_type = "2", # optional
  track_history_column_list = None, # optional
  track_history_except_column_list = None, # optional
  name = None, # optional
  once = False # optional
)