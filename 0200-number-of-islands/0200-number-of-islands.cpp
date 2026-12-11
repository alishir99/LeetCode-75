class Solution {
public:
    int numIslands(vector<vector<char>>& grid) {
        int row = grid.size(); 
        int col = grid[0].size(); 
        int count =0;
        auto dfs = [&](this auto& self, int r, int c)-> void{
            if(r<0 || r>=row || c<0 || c>=col || grid[r][c]=='0') return;
            grid[r][c] = '0';
            self(r-1, c);
            self(r+1, c);
            self(r, c-1);
            self(r, c+1);       
        };
        for (int r=0; r<row; r++){
            for (int c=0; c<col; c++){
                if (grid[r][c]=='1'){
                    count ++; 
                    dfs(r, c);
                }
            }
        }
        return count; 
    }
};