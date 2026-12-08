permissionset 50100 "AWK CRM EXT"
{
    Assignable = true;
    Caption = 'Alpenwerk CRM Extensions';

    Permissions =
        page "AWK Customer Segment API" = X,
        codeunit "AWK Sales Events" = X;
}
