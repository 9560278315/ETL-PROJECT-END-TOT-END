import dlt

@dlt.table
def DimArtist_stg():
    df=spark.readStream.table("my_project_siyaram.silver.DimArtist")
    return df


dlt.create_streaming_table("DimArtist")
dlt.create_auto_cdc_flow(
  target = "DimArtist",
  source = "DimArtist_stg",
  keys = ["artist_id"],
  sequence_by = "updated_at",
  stored_as_scd_type = "2", # optional
  track_history_column_list = None, # optional
  track_history_except_column_list = None, # optional
  name = None, # optional
  once = False # optional
)