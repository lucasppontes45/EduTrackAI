// Stores temporary codes for email verification.
table verification_code {
  auth = false

  schema {
    int id
    timestamp created_at?=now
  
    // Reference to the user who requested verification.
    int user_id? {
      table = "user"
    }
  
    // The 4-digit verification code sent to the user.
    text code? filters=trim
  
    // Timestamp when the verification code expires.
    timestamp expires_at?
  
    // Indicates if the verification code has been successfully used.
    bool is_used?
  }

  index = [
    {type: "primary", field: [{name: "id"}]}
    {type: "gin", field: [{name: "xdo", op: "jsonb_path_op"}]}
    {type: "btree", field: [{name: "created_at", op: "desc"}]}
    {type: "btree", field: [{name: "user_id", op: "asc"}]}
    {type: "btree", field: [{name: "code", op: "asc"}]}
    {type: "btree", field: [{name: "expires_at", op: "asc"}]}
  ]
}