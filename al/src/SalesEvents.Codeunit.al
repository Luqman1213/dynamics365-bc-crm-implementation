codeunit 50100 "AWK Sales Events"
{
    // Copies customer data to the sales document when the customer is selected.
    [EventSubscriber(ObjectType::Table, Database::"Sales Header", 'OnAfterValidateEvent', 'Sell-to Customer No.', false, false)]
    local procedure CopyCustomerDataOnAfterValidateSellToCustomer(var Rec: Record "Sales Header"; var xRec: Record "Sales Header"; CurrFieldNo: Integer)
    var
        Customer: Record Customer;
    begin
        if Rec."Sell-to Customer No." = '' then
            exit;
        if not Customer.Get(Rec."Sell-to Customer No.") then
            exit;
        Rec."AWK Customer Segment" := Customer."AWK Customer Segment";
        Rec."AWK Delivery Instructions" := Customer."AWK Delivery Instructions";
    end;

    // Orders for occasional customers (segment C) without credit limit need prepayment terms.
    [EventSubscriber(ObjectType::Codeunit, Codeunit::"Release Sales Document", 'OnBeforeReleaseSalesDoc', '', false, false)]
    local procedure CheckPrepaymentOnBeforeReleaseSalesDoc(var SalesHeader: Record "Sales Header")
    var
        Customer: Record Customer;
        PrepaymentRequiredErr: Label 'Customer %1 is an occasional customer (segment C) without credit limit. Use payment terms %2 before releasing the order.', Comment = '%1 = customer no., %2 = payment terms code';
    begin
        if SalesHeader."Document Type" <> SalesHeader."Document Type"::Order then
            exit;
        if SalesHeader."AWK Customer Segment" <> SalesHeader."AWK Customer Segment"::C then
            exit;
        if not Customer.Get(SalesHeader."Bill-to Customer No.") then
            exit;
        if (Customer."Credit Limit (LCY)" = 0) and (SalesHeader."Payment Terms Code" <> 'VORAUS') then
            Error(PrepaymentRequiredErr, Customer."No.", 'VORAUS');
    end;
}
