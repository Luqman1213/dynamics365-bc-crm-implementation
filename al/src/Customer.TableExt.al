tableextension 50100 "AWK Customer" extends Customer
{
    fields
    {
        field(50100; "AWK Customer Segment"; Enum "AWK Customer Segment")
        {
            Caption = 'Customer Segment';
            DataClassification = CustomerContent;
        }
        field(50101; "AWK CRM Account Owner"; Code[50])
        {
            Caption = 'CRM Account Owner';
            DataClassification = EndUserIdentifiableInformation;
        }
        field(50102; "AWK Delivery Instructions"; Text[250])
        {
            Caption = 'Delivery Instructions';
            DataClassification = CustomerContent;
        }
    }
}
