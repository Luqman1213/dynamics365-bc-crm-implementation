enum 50100 "AWK Customer Segment"
{
    Extensible = true;
    Caption = 'Customer Segment';

    value(0; " ") { Caption = ' '; }
    value(1; "A") { Caption = 'A - Key Account'; }
    value(2; "B") { Caption = 'B - Regular'; }
    value(3; "C") { Caption = 'C - Occasional'; }
}
