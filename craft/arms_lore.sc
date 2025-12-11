Program ArmsLore;
{$Include 'all.inc'}

Begin
while true do begin
if Connected then begin
if TargetPresent then CancelTarget;
WaitTargetType(0x0F51);
UseSkill('Arms Lore');
Wait(3500);
Hungry(1,-1);
end;
wait(500)
end;
End.