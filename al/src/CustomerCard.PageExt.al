pageextension 50100 "AWK Customer Card" extends "Customer Card"
{
    layout
    {
        addlast(General)
        {
            field("AWK Customer Segment"; Rec."AWK Customer Segment")
            {
                ApplicationArea = All;
                ToolTip = 'Specifies the customer segment (A key account, B regular, C occasional), synchronised with Dynamics 365 Sales.';
            }
            field("AWK CRM Account Owner"; Rec."AWK CRM Account Owner")
            {
                ApplicationArea = All;
                ToolTip = 'Specifies the account owner of this customer in Dynamics 365 Sales.';
            }
            field("AWK Delivery Instructions"; Rec."AWK Delivery Instructions")
            {
                ApplicationArea = All;
                MultiLine = true;
                ToolTip = 'Specifies delivery instructions that are copied to new sales documents.';
            }
        }
    }
}
