#include<stdio.h>
int main(){

    char ch[100];
    printf("Enter UPPER-CASE string: ");
    gets(ch);

    for(int i = 0; ch[i] !='\0' ; i++){
        if(ch[i] >= 'A' && ch[i] <= 'z'){
            ch[i] =ch[i]+32;
        }

    }

printf("%s",ch);

}