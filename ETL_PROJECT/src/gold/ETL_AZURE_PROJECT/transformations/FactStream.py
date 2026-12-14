import dlt


@dlt.table

#saurce table
def factstream_stg():
    df=spark.readStream.table("my_project_siyaram.silver.FactStream")
    return df

#streaming table
dlt.create_streaming_table("FactStream")
    

dlt.create_auto_cdc_flow(
  target = "FactStream",
  source = "factstream_stg",
  keys = ["stream_id"],
  sequence_by = "stream_timestamp",
  stored_as_scd_type = "2", # optional
  track_history_column_list = None, # optional
  track_history_except_column_list = None, # optional
  name = None, # optional
  once = False # optional
)