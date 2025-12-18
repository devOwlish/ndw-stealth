Program ArmsLore;
var
t : Integer;
target : Cardinal;

{$Include 'all.inc'}

Begin
target := $0F51; {Target Type}
SetARStatus(true);
Finddistance := 2;
hungry(1,-1);
clearjournal;
while not Dead do
begin
 if Connected then
 begin
 Finddistance := 10;
 for t := 0 to 10 do
 begin
       if TargetPresent then CancelTarget;
       CheckSave;
       UseSkill('Item Identification');
       WaitTargetType(target);
       Wait(1000);
 end;
 Finddistance := 2;
 Hungry(1,-1);
 end;
end;
End.