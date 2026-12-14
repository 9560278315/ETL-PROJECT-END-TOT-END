import dlt
expectation={"Valid_id":"User_id is not null"}

@dlt.table
#add validation
@dlt.expect_all_or_fail(expectation)

#saurce table
def DimUser_stg():
    df=spark.readStream.table("my_project_siyaram.silver.DimUser")
    return df


#streaming table
dlt.create_streaming_table(
    name= "DimUser",
    expect_all_or_fail = expectation
                           
 )
dlt.create_auto_cdc_flow(
  target = "DimUser",
  source = "DimUser_stg",
  keys = ["user_id"],
  sequence_by = "updated_at",
  stored_as_scd_type = "2", # optional
  track_history_column_list = None, # optional
  track_history_except_column_list = None, # optional
  name = None, # optional
  once = False # optional
)