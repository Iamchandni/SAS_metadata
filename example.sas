libname mylib "C:\data\saslib";
%include "/home/user/includes/common.sas";

data work.sales;
  infile 'sales.csv' dlm=',';
  input id name $ amount;
run;

proc sort data=work.sales out=work.sales_sorted;
  by id;
run;

proc sql;
  create table work.summary as
  select id, sum(amount) as total
  from work.sales
  group by id;
quit;
