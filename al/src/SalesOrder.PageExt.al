pageextension 50101 "AWK Sales Order" extends "Sales Order"
{
    layout
    {
        addlast(General)
        {
            field("AWK Customer Segment"; Rec."AWK Customer Segment")
            {
                ApplicationArea = All;
                ToolTip = 'Specifies the segment of the customer at the time the order was created.';
            }
            field("AWK CRM Opportunity ID"; Rec."AWK CRM Opportunity ID")
            {
                ApplicationArea = All;
                ToolTip = 'Specifies the opportunity in Dynamics 365 Sales that this order comes from.';
            }
            field("AWK Delivery Instructions"; Rec."AWK Delivery Instructions")
            {
                ApplicationArea = All;
                MultiLine = true;
                ToolTip = 'Specifies the delivery instructions for this order.';
            }
        }
    }
}
