Program Cartography;

const
maptype = $14EB; // укажи тип пустой карты
Maked = $14EC; // укажи тип уже нарисованой карты
Chest = $4446DD42; // укажи ID контейнера, куда складывать нарисованные карты

{$Include 'all.inc'}

procedure getmap;
var k : Integer;
 begin
  if (Count(maptype) = 0) then
   begin
    FindType(maptype, Ground);
    if (findquantity > 0) then
     begin
      MoveItem((FindType(maptype, Ground)),1,backpack,0,0,0);
      CheckLag (30000);
      Wait(500);
     end;
   end
   else
   begin
    UOSay('У меня мало Maps! Подкиньте кто-то Maps!');
    k := 0;
    CheckLag (30000);
    while (k < 19) and (findquantity < 1) do
     begin
      wait(10000);
      k := k + 1;
      CheckLag (30000);
      findtype(maptype, ground);
     end;
    hungry(1, ground);
    CheckLag (30000);
    wait(1000);
    findtype(maptype, ground);
   end;
 end;

procedure dropmap;
 begin
  FindType(Maked,backpack);
  if FindCount > 0 then
   begin
    Repeat
    MoveItem(finditem, 0, Chest, 0, 0, 0);
    CheckLag (30000);
    wait(500);
    FindType(Maked,backpack);
    Until findcount = 0;
   end;
 end;

 Begin
  while not Dead do
   begin
    CheckSave;
    Hungry(1,Ground);
    CheckLag (30000);
    getmap;
    ClearJournal;
    WaitMenu('to create?','Local Map');
    // Укажи название карты, которую ты будешь делать ('to create?','1') World Map  Sea Chart
    WaitTargetObject(FindType(maptype, backpack));
    UseSkill('Cartography');
    CheckLag (30000);
    dropmap;
    Wait(9000);
   end;
 End.