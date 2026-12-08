tableextension 50101 "AWK Sales Header" extends "Sales Header"
{
    fields
    {
        field(50100; "AWK CRM Opportunity ID"; Text[100])
        {
            Caption = 'CRM Opportunity ID';
            DataClassification = CustomerContent;
        }
        field(50101; "AWK Delivery Instructions"; Text[250])
        {
            Caption = 'Delivery Instructions';
            DataClassification = CustomerContent;
        }
        field(50102; "AWK Customer Segment"; Enum "AWK Customer Segment")
        {
            Caption = 'Customer Segment';
            DataClassification = CustomerContent;
            Editable = false;
        }
    }
}
