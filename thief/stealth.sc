program Stealth;
var t : Integer;

{$Include 'all.inc'}

Begin
SetARStatus(true);
Hungry(1,-1);
While not Dead do
begin
If connected then
begin
for t := 0 to 10 do
begin
CheckSave;
If not hidden then
begin
UseSkill('Hiding');
wait(11000);
end;
UseSkill('Stealth');
wait(11000);
end;
Hungry(1,-1);
end;
end;
End.