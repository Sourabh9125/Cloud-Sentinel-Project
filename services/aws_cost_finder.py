import boto3


def cost_finder():

    ''' 
    This function find the cost of us-east-1(North virginia) you can chnage according to your need and also you have the set the timeperiod to get the cost of the selected.
    '''
    
    cost = boto3.client("ce", region_name="us-east-1")

    response = cost.get_cost_and_usage(
        TimePeriod={
            'Start': '2025-04-01',
            'End': '2025-04-30'
        },
        
        Granularity="MONTHLY",
        Metrics=['BlendedCost']
    )

    results = response["ResultsByTime"]

    for result in results:
        time = result["TimePeriod"]
        total_cost = result["Total"]
        final_amount = total_cost["BlendedCost"]

    return {
        "Time Period" : time,
        "Paid amount is" : final_amount
    }



