page 50100 "AWK Customer Segment API"
{
    PageType = API;
    APIPublisher = 'alpenwerk';
    APIGroup = 'crm';
    APIVersion = 'v1.0';
    EntityName = 'customerSegment';
    EntitySetName = 'customerSegments';
    SourceTable = Customer;
    DelayedInsert = true;
    InsertAllowed = false;
    DeleteAllowed = false;
    ODataKeyFields = SystemId;
    Caption = 'customerSegments', Locked = true;

    layout
    {
        area(Content)
        {
            repeater(Records)
            {
                field(id; Rec.SystemId) { Caption = 'id', Locked = true; Editable = false; }
                field(number; Rec."No.") { Caption = 'number', Locked = true; Editable = false; }
                field(displayName; Rec.Name) { Caption = 'displayName', Locked = true; Editable = false; }
                field(segment; Rec."AWK Customer Segment") { Caption = 'segment', Locked = true; }
                field(accountOwner; Rec."AWK CRM Account Owner") { Caption = 'accountOwner', Locked = true; }
                field(lastModifiedDateTime; Rec.SystemModifiedAt) { Caption = 'lastModifiedDateTime', Locked = true; Editable = false; }
            }
        }
    }
}
