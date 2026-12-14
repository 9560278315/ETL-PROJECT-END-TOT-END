import dlt

@dlt.table
def DimTrack_stg():
    df=spark.readStream.table("my_project_siyaram.silver.DimTrack")
    return df


dlt.create_streaming_table("DimTrack")
dlt.create_auto_cdc_flow(
  target = "DimTrack",
  source = "DimTrack_stg",
  keys = ["track_id"],
  sequence_by = "updated_at",
  stored_as_scd_type = "2", # optional
  track_history_column_list = None, # optional
  track_history_except_column_list = None, # optional
  name = None, # optional
  once = False # optional
)