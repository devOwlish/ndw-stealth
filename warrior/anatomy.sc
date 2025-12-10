Program AnimalLore;
var
t : Integer;
enemy : Cardinal;

{$Include 'all.inc'}

Begin
Enemy := $007DD14C;
SetARStatus(true);
Finddistance := 2;
hungry(1,backpack);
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
       NewMoveXY(GetX(enemy), GetY(enemy), True, 1, True);
       UseSkill('Anatomy');
       WaitTargetObject(enemy);
       Wait(10000);
 end;
 Finddistance := 2;
 Hungry(1,backpack);
 end;
end;
End.